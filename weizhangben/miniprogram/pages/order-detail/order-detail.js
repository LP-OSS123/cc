const db = require('../../utils/db.js');

Page({
  data: {
    order: null,
    statusMap: { pending: '待发货', shipped: '已发货', completed: '已完成' }
  },

  onLoad: function (options) {
    if (options.id) this.loadOrder(options.id);
  },

  async loadOrder(id) {
    try {
      const res = await db.getOrderById(id);
      this.setData({ order: res.data });
    } catch (err) {
      wx.showToast({ title: '加载失败，请返回重试', icon: 'none' });
    }
  },

  async changeStatus(e) {
    var that = this;
    var status = e.currentTarget.dataset.status;
    if (!that.data.order || !that.data.order._id) return;
    var labelMap = { shipped: '发货', completed: '完成', pending: '回退待发货' };
    var label = labelMap[status];
    var contentMap = {
      shipped: '标记后订单状态将更新为已发货',
      completed: '标记此订单为已完成？',
      pending: '将此订单回退为待发货状态？'
    };
    wx.showModal({
      title: status === 'pending' ? '确认回退' : '确认' + label,
      content: contentMap[status],
      success: async function (res) {
        if (res.confirm) {
          try {
            await db.updateOrderStatus(that.data.order._id, status);
            wx.showToast({ title: status === 'pending' ? '已回退' : '已标记' + label, icon: 'success', duration: 1000 });
            setTimeout(function () { wx.navigateBack(); }, 400);
          } catch (err) {
            wx.showToast({ title: '操作失败，请重试', icon: 'none' });
          }
        }
      }
    });
  },

  editOrder: function () {
    if (!this.data.order || !this.data.order._id) {
      wx.showToast({ title: '订单数据加载中', icon: 'none' });
      return;
    }
    wx.navigateTo({ url: '/pages/order-add/order-add?id=' + this.data.order._id });
  },

  formatTime: function (dateStr) {
    if (!dateStr) return '';
    var d = new Date(dateStr);
    var pad = function (n) { return n.toString().padStart(2, '0'); };
    return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()) + ' ' + pad(d.getHours()) + ':' + pad(d.getMinutes());
  }
});
