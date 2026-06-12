var config = require('./utils/config.js');

App({
  onLaunch: function () {
    if (!wx.cloud) {
      console.error('请使用 2.2.3 或以上的基础库以使用云能力');
    } else {
      wx.cloud.init({
        env: config.CLOUD_ENV_ID,
        traceUser: true,
      });
    }

    // 隐私协议授权处理
    if (wx.onNeedPrivacyAuthorization) {
      wx.onNeedPrivacyAuthorization(function (resolve, eventInfo) {
        // 弹出隐私协议弹窗，用户同意后调用 resolve
        wx.showModal({
          title: '隐私政策提示',
          content: '感谢您使用微账本！在使用我们的服务前，请您阅读并同意《隐私政策》。我们将严格按照政策保护您的个人信息安全。',
          confirmText: '同意',
          cancelText: '拒绝',
          success: function (res) {
            if (res.confirm) {
              resolve({ event: 'agree', buttonId: 'agree' });
            } else {
              resolve({ event: 'disagree', buttonId: 'disagree' });
            }
          },
          fail: function () {
            resolve({ event: 'disagree', buttonId: 'disagree' });
          }
        });
      });
    }
  }
});
