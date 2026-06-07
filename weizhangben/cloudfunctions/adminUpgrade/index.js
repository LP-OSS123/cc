const cloud = require('wx-server-sdk');
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV });
const db = cloud.database();

const ADMIN_PASSWORD = 'liu112233.';

exports.main = async (event, context) => {
  const { password, targetOpenid, days } = event;

  if (password !== ADMIN_PASSWORD) {
    return { ok: false, msg: '密码错误' };
  }

  if (!targetOpenid || !days) {
    return { ok: false, msg: '缺少参数' };
  }

  try {
    // 查找目标用户的 settings 文档
    const res = await db.collection('settings').where({
      _openid: targetOpenid
    }).get();

    if (res.data.length === 0) {
      return { ok: false, msg: '未找到该用户，请确认ID是否正确' };
    }

    var expiresAt = new Date();
    expiresAt.setDate(expiresAt.getDate() + days);

    await db.collection('settings').doc(res.data[0]._id).update({
      data: {
        plan: 'pro',
        maxOrders: -1,
        expiresAt: expiresAt
      }
    });

    return { ok: true, msg: '已开通专业版，有效期至 ' + expiresAt.toLocaleDateString() };
  } catch (err) {
    return { ok: false, msg: '操作失败：' + err.message };
  }
};
