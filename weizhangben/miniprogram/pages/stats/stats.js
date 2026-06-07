const db = require('../../utils/db.js');

Page({
  data: {
    selectedYear: 2026,
    selectedMonth: 1,
    pickerValue: '2026-01',
    monthAmount: '0.00',
    monthCount: 0,
    avgDaily: '0.00',
    dailyStats: [],
    statusDist: []
  },

  onShow: function () {
    var now = new Date();
    this.setData({
      selectedYear: now.getFullYear(),
      selectedMonth: now.getMonth() + 1,
      pickerValue: now.getFullYear() + '-' + pad(now.getMonth() + 1)
    });
    this.loadStats();
  },

  onMonthChange: function (e) {
    var val = e.detail.value;
    var parts = val.split('-');
    this.setData({
      selectedYear: parseInt(parts[0]),
      selectedMonth: parseInt(parts[1]),
      pickerValue: val
    });
    this.loadStats();
  },

  async loadStats() {
    var year = this.data.selectedYear;
    var month = this.data.selectedMonth - 1;

    try {
      var dailyStats = await db.getStatsDaily(year, month);
      var statusDist = await db.getStatusDistribution(year, month);
      var monthStats = await db.getMonthStatsFor(year, month);

      var maxAmount = 0;
      for (var i = 0; i < dailyStats.length; i++) {
        if (dailyStats[i].amount > maxAmount) maxAmount = dailyStats[i].amount;
      }
      for (var i = 0; i < dailyStats.length; i++) {
        dailyStats[i].percent = maxAmount > 0 ? Math.max((dailyStats[i].amount / maxAmount) * 100, 2) : 0;
      }

      var totalOrders = monthStats.count || 1;
      for (var i = 0; i < statusDist.length; i++) {
        statusDist[i].percent = Math.round((statusDist[i].count / totalOrders) * 100);
      }

      var daysInMonth = new Date(year, month + 1, 0).getDate();
      var days = daysInMonth;
      var now = new Date();
      if (year === now.getFullYear() && month === now.getMonth()) {
        days = Math.min(now.getDate(), daysInMonth);
      }
      var avgDaily = days > 0 ? (parseFloat(monthStats.amount) / days).toFixed(2) : '0.00';

      this.setData({
        monthAmount: monthStats.amount,
        monthCount: monthStats.count,
        avgDaily: avgDaily,
        dailyStats: dailyStats,
        statusDist: statusDist
      });
    } catch (err) {
      console.error('加载统计失败', err);
    }
  },

  goAddOrder: function () {
    wx.navigateTo({ url: '/pages/order-add/order-add' });
  }
});

function pad(n) {
  return n.toString().padStart(2, '0');
}
