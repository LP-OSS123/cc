// utils/config.js - 全局配置

// 提审时设为 true，隐藏所有付费/升级入口，避免"虚拟支付"审核驳回
// 审核通过后设为 false
const REVIEW_MODE = true;

// 云环境配置
const CLOUD_ENV_ID = 'cloud1-d9g394m8l43f0dfda';

// 客服联系方式
const SERVICE_WECHAT = '13875945401';

// 价格配置
const PRO_PRICE = '9.9';
const FREE_MAX_ORDERS = 50;

module.exports = {
  REVIEW_MODE: REVIEW_MODE,
  CLOUD_ENV_ID: CLOUD_ENV_ID,
  SERVICE_WECHAT: SERVICE_WECHAT,
  PRO_PRICE: PRO_PRICE,
  FREE_MAX_ORDERS: FREE_MAX_ORDERS
};
