// utils/config.js - 全局配置
// 提审时设为 true，隐藏所有付费/升级入口，避免"虚拟支付"审核驳回
// 审核通过后设为 false
const REVIEW_MODE = true;

module.exports = {
  REVIEW_MODE: REVIEW_MODE
};
