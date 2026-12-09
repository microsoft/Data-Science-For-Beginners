import { createApp } from 'vue';
import App from './App.vue';
import router from './router';
import { createQuizI18n } from './i18n';

const app = createApp(App).use(createQuizI18n()).use(router);
router.isReady().then(() => app.mount('#app'));
