const api = require('../../utils/api');
const app = getApp();

Page({
  data: {
    categories: [],
    activeCategory: '',
    dishes: [],
    cartCount: 0,
    loaded: false,
    imgErrors: {},
  },

  onShow() {
    this.refreshCartCount();
    this.loadCategories();
    this.loadDishes();
  },

  refreshCartCount() {
    this.setData({ cartCount: app.getCartCount() });
  },

  loadCategories() {
    api.getCategories().then(res => {
      this.setData({ categories: res.data });
    }).catch(() => {});
  },

  loadDishes() {
    const { activeCategory } = this.data;
    api.getDishes(activeCategory || null).then(res => {
      const dishes = res.data.map(d => ({ ...d, image_url: app.resolveImageUrl(d.image_url) }));
      this.setData({ dishes, loaded: true, imgErrors: {} });
    }).catch(() => {
      wx.showToast({ title: '加载失败', icon: 'none' });
    });
  },

  switchCategory(e) {
    const category = e.currentTarget.dataset.category;
    this.setData({ activeCategory: category, dishes: [] });
    this.loadDishes();
  },

  quickAdd(e) {
    const dishId = e.currentTarget.dataset.id;
    app.addToCart(dishId, 1);
    this.refreshCartCount();
    wx.showToast({ title: '已加入清单', icon: 'success', duration: 1200 });
  },

  goDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: '/pages/detail/detail?id=' + id });
  },

  onImageError(e) {
    const id = e.currentTarget.dataset.id;
    this.setData({ [`imgErrors.${id}`]: true });
  },

  goCart() {
    wx.switchTab({ url: '/pages/cart/cart' });
  },
});
