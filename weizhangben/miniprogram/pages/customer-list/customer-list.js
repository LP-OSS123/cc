const db = require('../../utils/db.js');

Page({
  data: {
    customers: [],
    keyword: ''
  },

  onShow: function () {
    this.loadCustomers();
  },

  async loadCustomers() {
    try {
      const res = await db.getCustomers(this.data.keyword);
      const customers = res.data.map(function (c) {
        c.totalSpentStr = (c.totalSpent || 0).toFixed(2);
        return c;
      });
      this.setData({ customers: customers });
    } catch (err) {
      wx.showToast({ title: '加载失败，下拉刷新重试', icon: 'none' });
    }
  },

  onSearch: function (e) {
    this.setData({ keyword: e.detail.value }, function () {
      this.loadCustomers();
    });
  },

  goDetail: function (e) {
    wx.navigateTo({ url: '/pages/customer-detail/customer-detail?id=' + e.currentTarget.dataset.id });
  }
});
