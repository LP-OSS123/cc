const cloud = require('wx-server-sdk');
cloud.init({ env: cloud.DYNAMIC_CURRENT_ENV });
const db = cloud.database();

exports.main = async (event, context) => {
  const wxContext = cloud.getWXContext();
  const openid = wxContext.OPENID;

  const res = await db.collection('settings').where({}).get();
  if (res.data.length === 0) {
    await db.collection('settings').add({
      data: { plan: 'free', maxOrders: 50, orderCount: 0 }
    });
    return { canAdd: true };
  }

  const settings = res.data[0];
  if (settings.plan === 'pro' || settings.maxOrders === -1) {
    return { canAdd: true };
  }

  return {
    canAdd: settings.orderCount < settings.maxOrders,
    current: settings.orderCount,
    max: settings.maxOrders
  };
};
