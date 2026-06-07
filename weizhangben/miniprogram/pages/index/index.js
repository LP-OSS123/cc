const db = require('../../utils/db.js');
const config = require('../../utils/config.js');

Page({
  data: {
    todayStats: { count: 0, amount: '0.00' },
    monthStats: { count: 0, amount: '0.00' },
    orderCount: 0,
    maxOrders: 50,
    isPro: false,
    usagePercent: 0,
    reviewMode: config.REVIEW_MODE,
    showLimitWarning: false
  },

  onShow: function () {
    this.loadData();
  },

  async loadData() {
    try {
      const [todayStats, monthStats, settings] = await Promise.all([
        db.getTodayStats(),
        db.getMonthStats(),
        db.getUserSettings()
      ]);
      var isPro = false;
      if (settings.plan === 'pro' && settings.expiresAt) {
        var now = new Date();
        var expires = new Date(settings.expiresAt);
        if (expires > now) isPro = true;
      }
      if (!isPro && settings.maxOrders === -1) isPro = true;
      const usagePercent = isPro ? 100 : Math.min((settings.orderCount / settings.maxOrders) * 100, 100);
      const showLimitWarning = !isPro && settings.orderCount >= 45;
      this.setData({ todayStats, monthStats, orderCount: settings.orderCount, maxOrders: settings.maxOrders, isPro, usagePercent: Math.round(usagePercent), reviewMode: config.REVIEW_MODE, showLimitWarning: showLimitWarning });
    } catch (err) {
      console.error('加载失败', err);
    }
  },

  goAddOrder: function () {
    wx.navigateTo({ url: '/pages/order-add/order-add' });
  }
});
