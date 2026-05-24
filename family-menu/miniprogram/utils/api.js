// API 请求封装
const app = getApp();

function request(url, options = {}) {
  return new Promise((resolve, reject) => {
    wx.request({
      url: app.globalData.apiBase + url,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'Content-Type': 'application/json',
      },
      success(res) {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          resolve(res.data);
        } else {
          wx.showToast({ title: res.data.detail || '请求失败', icon: 'none' });
          reject(res.data);
        }
      },
      fail(err) {
        wx.showToast({ title: '网络错误，请检查连接', icon: 'none' });
        reject(err);
      },
    });
  });
}

// 菜品相关
function getDishes(category) {
  let url = '/api/dishes';
  if (category) url += '?category=' + category;
  return request(url);
}
function getDishDetail(id) {
  return request('/api/dishes/' + id);
}

// 点菜相关
function submitOrder(userName, dishId, quantity, date) {
  return request('/api/orders', {
    method: 'POST',
    data: { user_name: userName, dish_id: dishId, quantity, order_date: date },
  });
}
function getOrders(date, userName) {
  let url = '/api/orders?';
  if (date) url += 'order_date=' + date;
  if (userName) url += '&user_name=' + userName;
  return request(url);
}
function deleteOrder(id) {
  return request('/api/orders/' + id, { method: 'DELETE' });
}
function updateOrderQuantity(id, quantity) {
  return request('/api/orders/' + id, { method: 'PUT', data: { quantity } });
}

// 汇总相关
function getSummary(date) {
  return request('/api/summary?order_date=' + date);
}
function getShoppingList(date) {
  return request('/api/summary/shopping-list?order_date=' + date);
}

// 用户
function registerUser(userName) {
  return request('/api/users/register', { method: 'POST', data: { user_name: userName } });
}

// 厨师
function addDish(data, password) {
  return request('/api/dishes?password=' + password, { method: 'POST', data });
}
function updateDish(id, data, password) {
  return request('/api/dishes/' + id + '?password=' + password, { method: 'PUT', data });
}
function deleteDish(id, password) {
  return request('/api/dishes/' + id + '?password=' + password, { method: 'DELETE' });
}
function authChef(password) {
  return request('/api/auth/chef', { method: 'POST', data: { password } });
}
function getCategories() {
  return request('/api/categories');
}

module.exports = {
  getDishes, getDishDetail,
  submitOrder, getOrders, deleteOrder, updateOrderQuantity,
  getSummary, getShoppingList,
  registerUser,
  addDish, updateDish, deleteDish, authChef, getCategories,
};
