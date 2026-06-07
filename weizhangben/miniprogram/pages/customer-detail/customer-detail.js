const db = require('../../utils/db.js');

Page({
  data: {
    customer: null,
    orders: [],
    statusMap: { pending: '待发货', shipped: '已发货', completed: '已完成' }
  },

  onLoad: function (options) {
    if (options.id) this.loadCustomer(options.id);
  },

  async loadCustomer(id) {
    try {
      const res = await db.getCustomerById(id);
      const customer = res.data;
      customer.totalSpentStr = (customer.totalSpent || 0).toFixed(2);
      const orderRes = await db.getCustomerOrders(customer.name);
      const orders = orderRes.data.map(function (o) {
        o.createdAtStr = formatDate(o.createdAt);
        return o;
      });
      this.setData({ customer: customer, orders: orders });
    } catch (err) {
      console.error('加载失败', err);
    }
  },

  formatDate: function (dateStr) {
    return formatDate(dateStr);
  }
});

function formatDate(dateStr) {
  if (!dateStr) return '';
  var d = new Date(dateStr);
  var pad = function (n) { return n.toString().padStart(2, '0'); };
  return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
}
