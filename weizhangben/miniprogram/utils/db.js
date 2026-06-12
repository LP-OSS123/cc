const db = wx.cloud.database();
const _ = db.command;

// ========== 订单 ==========

function addOrder(data) {
  const order = {
    productName: data.productName,
    amount: parseFloat(data.amount),
    customerName: data.customerName,
    customerPhone: data.customerPhone || '',
    quantity: data.quantity || 1,
    status: 'pending',
    note: data.note || '',
    createdAt: new Date(),
    shippedAt: null,
    completedAt: null
  };
  return db.collection('orders').add({ data: order });
}

function getOrders({ status, keyword, skip = 0, limit = 20 } = {}) {
  let query = db.collection('orders').orderBy('createdAt', 'desc');
  if (status && status !== 'all') {
    query = query.where({ status: status });
  }
  if (keyword) {
    query = query.where(db.command.or([
      { productName: db.RegExp({ regexp: keyword, options: 'i' }) },
      { customerName: db.RegExp({ regexp: keyword, options: 'i' }) }
    ]));
  }
  return query.skip(skip).limit(limit).get();
}

function getOrderById(id) {
  return db.collection('orders').doc(id).get();
}

function updateOrderStatus(id, status) {
  const updateData = { status: status };
  if (status === 'shipped') {
    updateData.shippedAt = new Date();
  } else if (status === 'completed') {
    updateData.completedAt = new Date();
  } else if (status === 'pending') {
    updateData.shippedAt = null;
    updateData.completedAt = null;
  }
  return db.collection('orders').doc(id).update({ data: updateData });
}

function updateOrder(id, data) {
  return db.collection('orders').doc(id).update({
    data: {
      productName: data.productName,
      amount: parseFloat(data.amount),
      customerName: data.customerName,
      customerPhone: data.customerPhone || '',
      quantity: data.quantity || 1,
      note: data.note || ''
    }
  });
}

function deleteOrder(id) {
  return db.collection('orders').doc(id).remove();
}

// 批量更新订单状态
async function batchUpdateOrders(ids, status) {
  var updateData = { status: status };
  var now = new Date();
  if (status === 'shipped') {
    updateData.shippedAt = now;
  } else if (status === 'completed') {
    updateData.completedAt = now;
  } else if (status === 'pending') {
    updateData.shippedAt = null;
    updateData.completedAt = null;
  }

  // 云数据库批量更新 —— 逐个执行（小程序端无批量API）
  var results = [];
  for (var i = 0; i < ids.length; i++) {
    try {
      await db.collection('orders').doc(ids[i]).update({ data: updateData });
      results.push({ id: ids[i], ok: true });
    } catch (err) {
      results.push({ id: ids[i], ok: false, err: err });
    }
  }
  return results;
}

async function getTodayStats() {
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const tomorrow = new Date(today);
  tomorrow.setDate(tomorrow.getDate() + 1);
  const res = await db.collection('orders').where({
    createdAt: _.gte(today).and(_.lt(tomorrow))
  }).get();
  const orders = res.data;
  const totalAmount = orders.reduce((sum, o) => sum + (Number(o.amount) || 0), 0);
  return { count: orders.length, amount: totalAmount.toFixed(2) };
}

async function getMonthStats() {
  const now = new Date();
  const firstDay = new Date(now.getFullYear(), now.getMonth(), 1);
  const res = await db.collection('orders').where({
    createdAt: _.gte(firstDay)
  }).get();
  const orders = res.data;
  const totalAmount = orders.reduce((sum, o) => sum + (Number(o.amount) || 0), 0);
  return { count: orders.length, amount: totalAmount.toFixed(2) };
}

async function getStatsDaily(y, m) {
  var year = y || new Date().getFullYear();
  var month = m != null ? m : new Date().getMonth();
  var daysInMonth = new Date(year, month + 1, 0).getDate();
  var firstDay = new Date(year, month, 1);
  var lastDay = new Date(year, month + 1, 1);

  var res = await db.collection('orders').where({
    createdAt: _.gte(firstDay).and(_.lt(lastDay))
  }).get();

  var daily = [];
  for (var d = 1; d <= daysInMonth; d++) {
    var dayStart = new Date(year, month, d);
    var dayEnd = new Date(year, month, d + 1);
    var dayOrders = res.data.filter(function (o) {
      var t = new Date(o.createdAt);
      return t >= dayStart && t < dayEnd;
    });
    var dayAmount = dayOrders.reduce(function (s, o) { return s + (Number(o.amount) || 0); }, 0);
    daily.push({ day: d, count: dayOrders.length, amount: dayAmount });
  }
  return daily;
}

async function getStatusDistribution(y, m) {
  var statuses = ['pending', 'shipped', 'completed'];
  var names = ['待发货', '已发货', '已完成'];
  var colors = ['#D97706', '#4F46E5', '#059669'];
  var result = [];

  var firstDay, lastDay;
  if (y != null && m != null) {
    firstDay = new Date(y, m, 1);
    lastDay = new Date(y, m + 1, 1);
  }

  for (var i = 0; i < statuses.length; i++) {
    var query = db.collection('orders').where({ status: statuses[i] });
    if (firstDay) {
      query = query.where({ createdAt: _.gte(firstDay).and(_.lt(lastDay)) });
    }
    var res = await query.count();
    result.push({ status: statuses[i], name: names[i], count: res.total, color: colors[i] });
  }
  return result;
}

async function getMonthStatsFor(y, m) {
  var year = y || new Date().getFullYear();
  var month = m != null ? m : new Date().getMonth();
  var firstDay = new Date(year, month, 1);
  var lastDay = new Date(year, month + 1, 1);
  var res = await db.collection('orders').where({
    createdAt: _.gte(firstDay).and(_.lt(lastDay))
  }).get();
  var orders = res.data;
  var totalAmount = orders.reduce(function (sum, o) { return sum + (Number(o.amount) || 0); }, 0);
  return { count: orders.length, amount: totalAmount.toFixed(2) };
}

// ========== 客户 ==========

async function upsertCustomer(name, phone, orderAmount) {
  const exist = await db.collection('customers').where({ name: name }).get();
  if (exist.data.length > 0) {
    const customer = exist.data[0];
    return db.collection('customers').doc(customer._id).update({
      data: {
        totalOrders: _.inc(1),
        totalSpent: _.inc(parseFloat(orderAmount)),
        phone: phone || customer.phone,
        lastOrderAt: new Date()
      }
    });
  } else {
    return db.collection('customers').add({
      data: {
        name: name,
        phone: phone || '',
        totalOrders: 1,
        totalSpent: parseFloat(orderAmount),
        lastOrderAt: new Date()
      }
    });
  }
}

function getCustomers(keyword = '') {
  let query = db.collection('customers').orderBy('lastOrderAt', 'desc');
  if (keyword) {
    query = query.where({ name: db.RegExp({ regexp: keyword, options: 'i' }) });
  }
  return query.get();
}

function getCustomerById(id) {
  return db.collection('customers').doc(id).get();
}

function getCustomerOrders(customerName) {
  return db.collection('orders')
    .where({ customerName: customerName })
    .orderBy('createdAt', 'desc')
    .get();
}

// ========== 设置/订阅 ==========

async function getUserSettings() {
  const res = await db.collection('settings').where({}).get();
  if (res.data.length > 0) return res.data[0];
  const addRes = await db.collection('settings').add({
    data: { plan: 'free', maxOrders: 50, orderCount: 0, expiresAt: null }
  });
  return { _id: addRes._id, plan: 'free', maxOrders: 50, orderCount: 0, expiresAt: null };
}

function incrementOrderCount() {
  return db.collection('settings').where({}).update({
    data: { orderCount: _.inc(1) }
  });
}

async function canAddOrder() {
  const settings = await getUserSettings();
  var isPro = false;
  if (settings.plan === 'pro' && settings.expiresAt) {
    var now = new Date();
    var expires = new Date(settings.expiresAt);
    if (expires > now) isPro = true;
  }
  if (isPro || settings.maxOrders === -1) {
    return { canAdd: true };
  }
  return {
    canAdd: settings.orderCount < settings.maxOrders,
    current: settings.orderCount,
    max: settings.maxOrders
  };
}

module.exports = {
  addOrder, getOrders, getOrderById, updateOrderStatus, updateOrder, deleteOrder, batchUpdateOrders,
  getTodayStats, getMonthStats, getStatsDaily, getStatusDistribution, getMonthStatsFor,
  upsertCustomer, getCustomers, getCustomerById, getCustomerOrders,
  getUserSettings, incrementOrderCount, canAddOrder
};
