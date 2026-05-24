const api = require('../../utils/api');
const app = getApp();

const CATEGORY_NAMES = {
  "classic_meat": "经典荤菜", "quick_stir": "快手小炒",
  "vegetable": "素菜时蔬", "cold_dish": "凉菜开胃",
  "soup": "汤羹煲类", "seafood": "海鲜河鲜",
  "staple": "主食面饭", "trending": "网红新品",
};
const DIFF_NAMES = { "easy": "简单", "medium": "中等", "hard": "稍难" };

Page({
  data: {
    dishId: 0,
    dish: {},
    categoryName: '',
    difficultyName: '',
    ingredients: [],
    quantity: 1,
    imgFailed: false,
  },
  onLoad(options) {
    if (options.id) {
      this.setData({ dishId: parseInt(options.id) });
      this.loadDetail(options.id);
    }
    // 如果是从清单页回退的，取缓存中的数量
    const cart = app.globalData.cartItems;
    const id = parseInt(options.id);
    if (cart[id]) {
      this.setData({ quantity: cart[id] });
    }
  },
  loadDetail(id) {
    api.getDishDetail(id).then(res => {
      const d = res.data;
      d.image_url = app.resolveImageUrl(d.image_url);
      let ingredients = [];
      try {
        ingredients = JSON.parse(d.ingredients);
      } catch (e) {}
      this.setData({
        dish: d,
        categoryName: CATEGORY_NAMES[d.category] || d.category,
        difficultyName: DIFF_NAMES[d.difficulty] || d.difficulty,
        ingredients,
      });
    }).catch(() => {
      wx.showToast({ title: '加载失败', icon: 'none' });
    });
  },
  increase() {
    this.setData({ quantity: this.data.quantity + 1 });
  },
  decrease() {
    const q = this.data.quantity;
    if (q > 1) this.setData({ quantity: q - 1 });
  },
  addToCart() {
    const { dishId, quantity } = this.data;
    app.globalData.cartItems[dishId] = quantity;
    app.saveCart();
    wx.showToast({ title: '已加入清单', icon: 'success' });
    setTimeout(() => { wx.navigateBack(); }, 1200);
  },

  onImageError() {
    this.setData({ imgFailed: true });
  },
});
