const db = require('../../utils/db.js');

Page({
  data: {
    orders: [],
    activeStatus: 'all',
    keyword: '',
    statusMap: { pending: '待发货', shipped: '已发货', completed: '已完成' },
    // 多选模式
    selectMode: false,
    selectedIds: [],
    selectedMap: {},
    // FAB 位置
    fabX: 0,
    fabY: 0
  },

  onShow: function () {
    this.loadOrders();
    this.loadFabPosition();
  },

  // ========== 订单加载 ==========

  async loadOrders() {
    try {
      var res = await db.getOrders({
        status: this.data.activeStatus,
        keyword: this.data.keyword || undefined
      });
      var that = this;
      var orders = res.data.map(function (o) {
        o.createdAtStr = formatDate(o.createdAt);
        return o;
      });
      this.setData({ orders: orders });
    } catch (err) {
      wx.showToast({ title: '加载失败，下拉刷新重试', icon: 'none' });
    }
  },

  onFilter: function (e) {
    this.setData({ activeStatus: e.currentTarget.dataset.status }, function () {
      this.loadOrders();
    });
  },

  onSearch: function (e) {
    this.setData({ keyword: e.detail.value }, function () {
      this.loadOrders();
    });
  },

  goDetail: function (e) {
    if (this.data.selectMode) return;
    wx.navigateTo({ url: '/pages/order-detail/order-detail?id=' + e.currentTarget.dataset.id });
  },

  goAddOrder: function () {
    wx.navigateTo({ url: '/pages/order-add/order-add' });
  },

  // ========== 多选模式 ==========

  toggleSelectMode: function () {
    var newMode = !this.data.selectMode;
    this.setData({
      selectMode: newMode,
      selectedIds: [],
      selectedMap: {}
    });
  },

  // 根据 selectedIds 重建 selectedMap（WXML 不支持 indexOf，用 object key 代替）
  _buildMap: function (ids) {
    var map = {};
    for (var i = 0; i < ids.length; i++) {
      map[ids[i]] = true;
    }
    return map;
  },

  onSelectOrder: function (e) {
    var id = e.currentTarget.dataset.id;
    var ids = this.data.selectedIds.slice();
    var idx = ids.indexOf(id);
    if (idx >= 0) {
      ids.splice(idx, 1);
    } else {
      ids.push(id);
    }
    this.setData({
      selectedIds: ids,
      selectedMap: this._buildMap(ids)
    });
  },

  onSelectAll: function () {
    var ids;
    if (this.data.selectedIds.length === this.data.orders.length) {
      ids = [];
    } else {
      ids = this.data.orders.map(function (o) { return o._id; });
    }
    this.setData({
      selectedIds: ids,
      selectedMap: this._buildMap(ids)
    });
  },

  batchMarkAs: function (e) {
    var that = this;
    var status = e.currentTarget.dataset.status;
    var count = this.data.selectedIds.length;
    if (count === 0) {
      wx.showToast({ title: '请先选择订单', icon: 'none' });
      return;
    }
    var labelMap = { pending: '待发货', shipped: '已发货', completed: '已完成' };
    var label = labelMap[status] || status;
    wx.showModal({
      title: '确认批量操作',
      content: '将 ' + count + ' 条订单标记为' + label + '？',
      success: async function (res) {
        if (!res.confirm) return;
        wx.showLoading({ title: '处理中...' });
        try {
          await db.batchUpdateOrders(that.data.selectedIds, status);
          wx.hideLoading();
          wx.showToast({ title: '已批量标记为' + label, icon: 'success' });
          that.setData({ selectMode: false, selectedIds: [], selectedMap: {} });
          that.loadOrders();
        } catch (err) {
          wx.hideLoading();
          wx.showToast({ title: '操作失败', icon: 'none' });
        }
      }
    });
  },

  // ========== FAB 拖动 ==========

  loadFabPosition: function () {
    try {
      var pos = wx.getStorageSync('fab_position');
      if (pos) {
        this.setData({ fabX: pos.x, fabY: pos.y });
      }
    } catch (e) {}
  },

  onFabTouchStart: function (e) {
    this._fabStartX = e.touches[0].clientX;
    this._fabStartY = e.touches[0].clientY;
    this._fabOrigX = this.data.fabX;
    this._fabOrigY = this.data.fabY;
    this._fabMoved = false;
  },

  onFabTouchMove: function (e) {
    var dx = e.touches[0].clientX - this._fabStartX;
    var dy = e.touches[0].clientY - this._fabStartY;
    if (Math.abs(dx) > 5 || Math.abs(dy) > 5) {
      this._fabMoved = true;
    }
    var newX = this._fabOrigX + dx;
    var newY = this._fabOrigY + dy;
    this.setData({ fabX: newX, fabY: newY });
  },

  onFabTouchEnd: function (e) {
    if (!this._fabMoved) {
      this.goAddOrder();
      return;
    }
    try {
      wx.setStorageSync('fab_position', {
        x: this.data.fabX,
        y: this.data.fabY
      });
    } catch (e) {}
  }
});

function formatDate(dateStr) {
  if (!dateStr) return '';
  var d = new Date(dateStr);
  var pad = function (n) { return n.toString().padStart(2, '0'); };
  return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
}
