const api = require('../../utils/api');
const app = getApp();

Page({
  data: {
    userName: '',
    cartItems: [],
    totalCount: 0,
    allDishes: {},  // {id: detail}
    imgErrors: {},
  },

  onShow() {
    this.setData({ userName: app.globalData.userName });
    this.refreshCart();
  },

  refreshCart() {
    const cart = app.globalData.cartItems;
    const items = [];
    // 加载每个菜品的详情
    const dishIds = Object.keys(cart).filter(id => cart[id] > 0);
    if (dishIds.length === 0) {
      this.setData({ cartItems: [], totalCount: 0, imgErrors: {} });
      return;
    }
    // 批量加载
    const promises = dishIds.map(id =>
      api.getDishDetail(id).then(res => {
        const d = res.data;
        items.push({
          dishId: d.id,
          name: d.name,
          flavor: d.flavor,
          image_url: app.resolveImageUrl(d.image_url),
          quantity: cart[d.id],
        });
      }).catch(() => {})
    );
    Promise.all(promises).then(() => {
      const totalCount = items.reduce((s, i) => s + i.quantity, 0);
      this.setData({ cartItems: items, totalCount });
      // 同时更新 tabBar 角标
      wx.setTabBarBadge({ index: 1, text: String(totalCount) });
    });
  },

  onNameInput(e) {
    const userName = e.detail.value.trim();
    this.setData({ userName });
    app.globalData.userName = userName;
    wx.setStorageSync('userName', userName);
  },

  increase(e) {
    const dishId = e.currentTarget.dataset.id;
    app.addToCart(dishId, 1);
    this.refreshCart();
  },
  decrease(e) {
    const dishId = e.currentTarget.dataset.id;
    app.removeFromCart(dishId);
    this.refreshCart();
  },

  onImageError(e) {
    const id = e.currentTarget.dataset.id;
    this.setData({ [`imgErrors.${id}`]: true });
  },

  submitOrder() {
    const { userName, cartItems } = this.data;
    if (!userName) {
      wx.showToast({ title: '请输入昵称', icon: 'none' });
      return;
    }
    const today = this.getToday();
    const promises = cartItems.map(item =>
      api.submitOrder(userName, item.dishId, item.quantity, today)
    );
    wx.showLoading({ title: '提交中...' });
    Promise.all(promises).then(() => {
      wx.hideLoading();
      wx.showToast({ title: '点菜成功！', icon: 'success' });
      app.clearCart();
      setTimeout(() => wx.switchTab({ url: '/pages/index/index' }), 1000);
    }).catch(() => {
      wx.hideLoading();
      wx.showToast({ title: '提交失败，请稍后再试', icon: 'none' });
    });
  },

  getToday() {
    const d = new Date();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${d.getFullYear()}-${m}-${day}`;
  },
});
