const db = require('../../utils/db.js');
const config = require('../../utils/config.js');

Page({
  data: {
    orderCount: 0,
    maxOrders: 50,
    isPro: false,
    usagePercent: 0,
    userId: '点击获取',
    remainDays: 0,
    expireDate: '',
    showModal: false,
    reviewMode: config.REVIEW_MODE,
    expireWarning: false,
    showLimitWarning: false,
    serviceWechat: config.SERVICE_WECHAT
  },

  onShow: function () {
    this.loadSettings();
  },

  async loadSettings() {
    try {
      var settings = await db.getUserSettings();
      var isPro = false;
      var remainDays = 0;
      var expireDate = '';

      if (settings.plan === 'pro' && settings.expiresAt) {
        var now = new Date();
        var expires = new Date(settings.expiresAt);
        if (expires > now) {
          isPro = true;
          remainDays = Math.ceil((expires - now) / (1000 * 60 * 60 * 24));
          var pad = function (n) { return n.toString().padStart(2, '0'); };
          expireDate = expires.getFullYear() + '-' + pad(expires.getMonth() + 1) + '-' + pad(expires.getDate());
        }
      }

      var usagePercent = isPro ? 100 : Math.min((settings.orderCount / settings.maxOrders) * 100, 100);
      var expireWarning = isPro && remainDays > 0 && remainDays <= 3;
      var showLimitWarning = !isPro && settings.orderCount >= 45;

      this.setData({
        orderCount: settings.orderCount,
        maxOrders: settings.maxOrders,
        isPro: isPro,
        usagePercent: Math.round(usagePercent),
        remainDays: remainDays,
        expireDate: expireDate,
        reviewMode: config.REVIEW_MODE,
        serviceWechat: config.SERVICE_WECHAT,
        expireWarning: expireWarning,
        showLimitWarning: showLimitWarning
      });
    } catch (err) {
      console.error('加载失败', err);
    }
  },

  copyId: function () {
    var that = this;
    wx.cloud.callFunction({
      name: 'getOpenid',
      success: function (res) {
        var openid = res.result.openid;
        that.setData({ userId: openid.substring(0, 12) + '...' });
        wx.setClipboardData({
          data: openid,
          success: function () {
            wx.showToast({ title: '完整ID已复制', icon: 'success' });
          }
        });
      },
      fail: function () {
        wx.showToast({ title: '获取失败，请稍后再试', icon: 'none' });
      }
    });
  },

  copyWechat: function () {
    wx.setClipboardData({
      data: config.SERVICE_WECHAT,
      success: function () {
        wx.showToast({ title: '微信号已复制', icon: 'success' });
      }
    });
  },

  openUpgrade: function () {
    if (this.data.reviewMode) return;
    this.setData({ showModal: true });
  },

  closeUpgrade: function () {
    this.setData({ showModal: false });
  },

  doCopyWechat: function () {
    wx.setClipboardData({
      data: config.SERVICE_WECHAT,
      success: function () {
        wx.showToast({ title: '微信号已复制', icon: 'success' });
      }
    });
  },

  goAdmin: function () {
    wx.navigateTo({ url: '/pages/admin/admin' });
  },

  goPrivacy: function () {
    wx.navigateTo({ url: '/pages/privacy/privacy' });
  },

  goAgreement: function () {
    wx.navigateTo({ url: '/pages/agreement/agreement' });
  }
});
