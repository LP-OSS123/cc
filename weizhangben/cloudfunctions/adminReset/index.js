const cloud = require('wx-server-sdk');
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV });
const db = cloud.database();

const ADMIN_PASSWORD = 'liu112233.';

exports.main = async function (event, context) {
  var password = event.password;
  var targetOpenid = event.targetOpenid;

  if (password !== ADMIN_PASSWORD) {
    return { ok: false, msg: '密码错误' };
  }

  if (!targetOpenid) {
    return { ok: false, msg: '缺少用户ID' };
  }

  try {
    var ordersRes = await db.collection('orders').where({ _openid: targetOpenid }).get();
    for (var i = 0; i < ordersRes.data.length; i++) {
      await db.collection('orders').doc(ordersRes.data[i]._id).remove();
    }

    var customersRes = await db.collection('customers').where({ _openid: targetOpenid }).get();
    for (var i = 0; i < customersRes.data.length; i++) {
      await db.collection('customers').doc(customersRes.data[i]._id).remove();
    }

    var settingsRes = await db.collection('settings').where({ _openid: targetOpenid }).get();
    for (var i = 0; i < settingsRes.data.length; i++) {
      await db.collection('settings').doc(settingsRes.data[i]._id).remove();
    }

    return {
      ok: true,
      msg: '已重置，共删除 ' + ordersRes.data.length + ' 条订单、' + customersRes.data.length + ' 个客户'
    };
  } catch (err) {
    return { ok: false, msg: '重置失败：' + err.message };
  }
};
