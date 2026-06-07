Page({
  data: {
    upgradePwd: '',
    targetOpenid: '',
    days: '30',
    upgradeMsg: '',
    upgradeOk: false,
    resetPwd: '',
    resetOpenid: '',
    resetMsg: '',
    resetOk: false
  },

  onFieldChange: function (e) {
    var field = e.currentTarget.dataset.field;
    this.setData({ [field]: e.detail.value });
  },

  doUpgrade: function () {
    var that = this;
    if (!this.data.upgradePwd || !this.data.targetOpenid || !this.data.days) {
      wx.showToast({ title: '请填写完整信息', icon: 'none' });
      return;
    }

    wx.showLoading({ title: '处理中...' });
    wx.cloud.callFunction({
      name: 'adminUpgrade',
      data: {
        password: this.data.upgradePwd,
        targetOpenid: this.data.targetOpenid,
        days: parseInt(this.data.days)
      },
      success: function (res) {
        wx.hideLoading();
        that.setData({ upgradeMsg: res.result.msg, upgradeOk: res.result.ok });
        if (res.result.ok) wx.showToast({ title: '开通成功', icon: 'success' });
      },
      fail: function (err) {
        wx.hideLoading();
        that.setData({ upgradeMsg: '请求失败：' + err.errMsg, upgradeOk: false });
      }
    });
  },

  doReset: function () {
    var that = this;
    if (!this.data.resetPwd || !this.data.resetOpenid) {
      wx.showToast({ title: '请填写完整信息', icon: 'none' });
      return;
    }

    wx.showModal({
      title: '确认重置',
      content: '将删除该用户所有数据，不可恢复！',
      confirmText: '确认重置',
      confirmColor: '#FF3B30',
      success: function (modalRes) {
        if (!modalRes.confirm) return;

        wx.showLoading({ title: '重置中...' });
        wx.cloud.callFunction({
          name: 'adminReset',
          data: {
            password: that.data.resetPwd,
            targetOpenid: that.data.resetOpenid
          },
          success: function (res) {
            wx.hideLoading();
            that.setData({ resetMsg: res.result.msg, resetOk: res.result.ok });
            if (res.result.ok) wx.showToast({ title: '重置成功', icon: 'success' });
          },
          fail: function (err) {
            wx.hideLoading();
            that.setData({ resetMsg: '请求失败：' + err.errMsg, resetOk: false });
          }
        });
      }
    });
  }
});
