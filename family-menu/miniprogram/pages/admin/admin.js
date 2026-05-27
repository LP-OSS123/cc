const api = require('../../utils/api');
const app = getApp();

const CATEGORY_NAMES = {
  "classic_meat": "经典荤菜", "quick_stir": "快手小炒",
  "vegetable": "素菜时蔬", "cold_dish": "凉菜开胃",
  "soup": "汤羹煲类", "seafood": "海鲜河鲜",
  "staple": "主食面饭", "trending": "网红新品",
};
const CATEGORY_KEYS = Object.keys(CATEGORY_NAMES);

Page({
  data: {
    // 认证
    authorized: false,
    password: '',

    // Tab
    activeTab: 'orders',

    // 订单
    currentDate: '',
    displayDate: '',
    orders: [],
    totalOrders: 0,
    totalServings: 0,
    totalDishes: 0,
    ordersByUser: [],

    // 采购清单
    showShopList: false,
    shopList: [],

    // 菜谱管理
    categories: [],
    categoryNames: CATEGORY_KEYS.map(k => CATEGORY_NAMES[k]),
    categoryMap: CATEGORY_NAMES,
    manageCategory: '',
    manageDishes: [],

    // 表单
    showForm: false,
    editingDish: null,
    formData: { name: '', category: 'classic_meat', image_url: '', flavor: '', ingredients: '', difficulty: 'easy', description: '' },
    formCategoryIdx: 0,
    formDiffIdx: 0,
    difficultyOptions: ['简单', '中等', '稍难'],
    diffValueMap: ['easy', 'medium', 'hard'],

    // 图片加载失败标记
    imgErrors: {},
  },

  onShow() {
    if (this.data.authorized) {
      this.setData({ currentDate: this.getToday(), displayDate: this.getToday() });
      this.loadCategories();
      this.loadOrders();
      if (this.data.activeTab === 'dishes') this.loadManageDishes();
    }
  },

  // ── 认证 ──
  onPwdInput(e) { this.setData({ password: e.detail.value }); },
  doAuth() {
    api.authChef(this.data.password).then(res => {
      if (res.success) {
        this.setData({ authorized: true, currentDate: this.getToday(), displayDate: this.getToday() });
        this.loadCategories();
        this.loadOrders();
      }
    }).catch(() => {
      wx.showToast({ title: '密码错误', icon: 'none' });
    });
  },

  // ── Tab ──
  switchTab(e) {
    const tab = e.currentTarget.dataset.tab;
    this.setData({ activeTab: tab });
    if (tab === 'dishes') this.loadManageDishes();
  },

  // ── 日期 ──
  getToday() {
    const d = new Date();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${d.getFullYear()}-${m}-${day}`;
  },
  prevDay() {
    const d = new Date(this.data.currentDate);
    d.setDate(d.getDate() - 1);
    const ds = d.toISOString().split('T')[0];
    this.setData({ currentDate: ds, displayDate: ds });
    this.loadOrders();
  },
  nextDay() {
    const d = new Date(this.data.currentDate);
    d.setDate(d.getDate() + 1);
    const ds = d.toISOString().split('T')[0];
    this.setData({ currentDate: ds, displayDate: ds });
    this.loadOrders();
  },

  // ── 订单 ──
  loadOrders() {
    api.getOrders(this.data.currentDate).then(res => {
      const orders = res.data;
      // 按用户分组
      const userMap = {};
      orders.forEach(o => {
        if (!userMap[o.user_name]) {
          userMap[o.user_name] = { user_name: o.user_name, items: [], time: o.order_date };
        }
        userMap[o.user_name].items.push({
          dish_id: o.dish_id,
          dish_name: o.dish_name,
          quantity: o.quantity,
        });
      });
      const ordersByUser = Object.values(userMap);
      const totalServings = orders.reduce((s, o) => s + (o.quantity || 1), 0);
      const dishIds = new Set(orders.map(o => o.dish_id));
      this.setData({
        orders,
        ordersByUser,
        totalOrders: ordersByUser.length,
        totalServings,
        totalDishes: dishIds.size,
      });
    }).catch(() => {});
  },

  // ── 采购清单 ──
  loadShoppingList() {
    api.getShoppingList(this.data.currentDate).then(res => {
      const groups = res.data;
      const list = Object.keys(groups).map(name => ({ name, items: groups[name] }));
      this.setData({ shopList: list, showShopList: true });
    }).catch(() => {});
  },
  hideShopList() { this.setData({ showShopList: false }); },

  // ── 菜谱管理 ──
  loadCategories() {
    api.getCategories().then(res => {
      this.setData({ categories: res.data });
    }).catch(() => {});
  },
  filterManage(e) {
    const cat = e.currentTarget.dataset.category;
    this.setData({ manageCategory: cat });
    this.loadManageDishes();
  },
  loadManageDishes() {
    const { manageCategory } = this.data;
    api.getDishes(manageCategory || null).then(res => {
      const dishes = res.data.map(d => ({ ...d, image_url: app.resolveImageUrl(d.image_url) }));
      this.setData({ manageDishes: dishes, imgErrors: {} });
    }).catch(() => {});
  },

  // ── 添加/编辑表单 ──
  showAddForm() {
    this.setData({
      showForm: true,
      editingDish: null,
      formData: { name: '', category: 'classic_meat', image_url: '', flavor: '', ingredients: '', difficulty: 'easy', description: '' },
      formCategoryIdx: 0,
      formDiffIdx: 0,
    });
  },
  editDish(e) {
    const id = e.currentTarget.dataset.id;
    api.getDishDetail(id).then(res => {
      const d = res.data;
      this.setData({
        showForm: true,
        editingDish: d,
        formData: { name: d.name, category: d.category, image_url: d.image_url, flavor: d.flavor, ingredients: d.ingredients, difficulty: d.difficulty, description: d.description },
        formCategoryIdx: CATEGORY_KEYS.indexOf(d.category),
        formDiffIdx: ['easy', 'medium', 'hard'].indexOf(d.difficulty),
      });
    }).catch(() => {});
  },
  hideForm() { this.setData({ showForm: false }); },
  onFormField(e) {
    const { field } = e.currentTarget.dataset;
    const val = e.detail.value;
    this.setData({ [`formData.${field}`]: val });
  },
  onCategoryChange(e) {
    const idx = parseInt(e.detail.value);
    this.setData({ formCategoryIdx: idx, 'formData.category': CATEGORY_KEYS[idx] });
  },
  onDiffChange(e) {
    const idx = parseInt(e.detail.value);
    this.setData({ formDiffIdx: idx, 'formData.difficulty': this.data.diffValueMap[idx] });
  },
  saveDish() {
    const { formData, editingDish, password } = this.data;
    if (!formData.name.trim()) {
      wx.showToast({ title: '请输入菜名', icon: 'none' });
      return;
    }
    // 处理食材：如果是逗号分隔字符串则转为 JSON 数组
    let ingredientsStr = formData.ingredients;
    if (ingredientsStr && ingredientsStr.includes('，') || ingredientsStr.includes(',')) {
      const arr = ingredientsStr.split(/[，,]/).map(s => s.trim()).filter(Boolean);
      ingredientsStr = JSON.stringify(arr);
    }

    const payload = { ...formData, ingredients: ingredientsStr };

    if (editingDish) {
      api.updateDish(editingDish.id, payload, password).then(() => {
        wx.showToast({ title: '修改成功', icon: 'success' });
        this.hideForm();
        this.loadManageDishes();
        this.loadCategories();
      }).catch(() => {});
    } else {
      api.addDish(payload, password).then(() => {
        wx.showToast({ title: '添加成功', icon: 'success' });
        this.hideForm();
        this.loadManageDishes();
        this.loadCategories();
      }).catch(() => {});
    }
  },
  deleteDish(e) {
    const id = e.currentTarget.dataset.id;
    wx.showModal({
      title: '确认删除',
      content: '删除后无法恢复，确定要删除这个菜品吗？',
      success: (res) => {
        if (res.confirm) {
          api.deleteDish(id, this.data.password).then(() => {
            wx.showToast({ title: '已删除', icon: 'success' });
            this.loadManageDishes();
            this.loadCategories();
          }).catch(() => {});
        }
      },
    });
  },

  onImageError(e) {
    const id = e.currentTarget.dataset.id;
    this.setData({ [`imgErrors.${id}`]: true });
  },
});
