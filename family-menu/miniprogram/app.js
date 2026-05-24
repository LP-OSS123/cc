App({
  globalData: {
    userName: '',
    apiBase: 'http://192.168.3.2:8000', // 开发环境用本机局域网IP，部署后改为 ngrok HTTPS 地址
    cartItems: {},  // {dishId: quantity}
  },

  onLaunch() {
    // 读取本地缓存的用户名
    const userName = wx.getStorageSync('userName');
    if (userName) {
      this.globalData.userName = userName;
    }
    // 读取购物车缓存
    const cartItems = wx.getStorageSync('cartItems');
    if (cartItems) {
      this.globalData.cartItems = cartItems;
    }
  },

  saveCart() {
    wx.setStorageSync('cartItems', this.globalData.cartItems);
  },

  clearCart() {
    this.globalData.cartItems = {};
    wx.removeStorageSync('cartItems');
  },

  addToCart(dishId, quantity = 1) {
    const cart = this.globalData.cartItems;
    cart[dishId] = (cart[dishId] || 0) + quantity;
    this.saveCart();
  },

  removeFromCart(dishId) {
    const cart = this.globalData.cartItems;
    if (cart[dishId] && cart[dishId] > 1) {
      cart[dishId]--;
    } else {
      delete cart[dishId];
    }
    this.saveCart();
  },

  getCartCount() {
    return Object.values(this.globalData.cartItems).reduce((a, b) => a + b, 0);
  },

  // 解析图片URL：相对路径自动拼接 apiBase，绝对URL直接返回
  resolveImageUrl(url) {
    if (!url) return '';
    if (url.startsWith('http://') || url.startsWith('https://')) return url;
    return this.globalData.apiBase + url;
  },
});
