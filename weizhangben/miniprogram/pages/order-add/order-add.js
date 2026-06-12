const db = require('../../utils/db.js');
const config = require('../../utils/config.js');

Page({
  data: {
    isEdit: false,
    orderId: '',
    productName: '',
    amount: '',
    customerName: '',
    customerPhone: '',
    quantity: '1',
    note: '',
    submitting: false,
    currentTime: ''
  },

  onLoad: function (options) {
    this.setData({ currentTime: formatNow() });
    if (options.id) {
      this.setData({ isEdit: true, orderId: options.id });
      wx.setNavigationBarTitle({ title: '编辑订单' });
      this.loadOrder(options.id);
    }
  },

  async loadOrder(id) {
    try {
      const res = await db.getOrderById(id);
      const order = res.data;
      this.setData({
        productName: order.productName,
        amount: String(order.amount),
        customerName: order.customerName,
        customerPhone: order.customerPhone || '',
        quantity: String(order.quantity || 1),
        note: order.note || ''
      });
    } catch (err) {
      wx.showToast({ title: '加载订单失败', icon: 'none' });
    }
  },

  onFieldChange: function (e) {
    const field = e.currentTarget.dataset.field;
    this.setData({ [field]: e.detail.value });
  },

  async onSubmit() {
    const { productName, amount, customerName } = this.data;

    if (!productName.trim()) { wx.showToast({ title: '请输入商品名称', icon: 'none' }); return; }
    if (!amount || isNaN(parseFloat(amount)) || parseFloat(amount) <= 0) { wx.showToast({ title: '请输入有效金额', icon: 'none' }); return; }
    if (!customerName.trim()) { wx.showToast({ title: '请输入客户姓名', icon: 'none' }); return; }

    if (!this.data.isEdit && !config.REVIEW_MODE) {
      const limit = await db.canAddOrder();
      if (!limit.canAdd) {
        // 获取 openid 用于升级
        var that = this;
        wx.cloud.callFunction({
          name: 'getOpenid',
          success: function (res) {
            var openid = res.result.openid;
            wx.showModal({
              title: '订单数已达上限',
              content: '免费版最多记录 ' + limit.max + ' 条，当前已有 ' + limit.current + ' 条。\n\n升级请加客服微信 ' + config.SERVICE_WECHAT + '\n并发送你的用户ID完成开通',
              confirmText: '复制ID',
              cancelText: '关闭',
              success: function (modalRes) {
                if (modalRes.confirm) {
                  wx.setClipboardData({
                    data: openid,
                    success: function () {
                      wx.showToast({ title: '用户ID已复制，请发送给客服', icon: 'none', duration: 2000 });
                    }
                  });
                }
              }
            });
          },
          fail: function () {
            wx.showModal({
              title: '订单数已达上限',
              content: '免费版最多记录 ' + limit.max + ' 条，当前已有 ' + limit.current + ' 条。\n\n请前往「我的」页面联系客服升级',
              confirmText: '去升级',
              success: function (modalRes) { if (modalRes.confirm) wx.switchTab({ url: '/pages/mine/mine' }); }
            });
          }
        });
        return;
      }
    }

    this.setData({ submitting: true });

    try {
      var data = {
        productName: productName.trim(),
        amount: amount,
        customerName: customerName.trim(),
        customerPhone: this.data.customerPhone.trim(),
        quantity: parseInt(this.data.quantity) || 1,
        note: this.data.note.trim()
      };

      if (this.data.isEdit) {
        await db.updateOrder(this.data.orderId, data);
      } else {
        await db.addOrder(data);
        await db.upsertCustomer(data.customerName, data.customerPhone, data.amount);
        await db.incrementOrderCount();
      }

      wx.showToast({ title: this.data.isEdit ? '更新成功' : '保存成功', icon: 'success', duration: 1000 });
      setTimeout(function () { wx.navigateBack(); }, 400);
    } catch (err) {
      wx.showToast({ title: '保存失败，请重试', icon: 'none' });
    }
    this.setData({ submitting: false });
  }
});

function formatNow() {
  var d = new Date();
  var pad = function (n) { return n.toString().padStart(2, '0'); };
  return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()) + ' ' + pad(d.getHours()) + ':' + pad(d.getMinutes());
}
