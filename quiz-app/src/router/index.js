import { createRouter, createWebHistory } from 'vue-router';
import Home from '@/views/Home.vue';
import Quiz from '@/components/Quiz.vue';
import NotFound from '@/views/NotFound.vue';

export function createQuizRouter(history = createWebHistory(import.meta.env.BASE_URL)) {
	return createRouter({
		history,
		routes: [
			{
				path: '/',
				name: 'home',
				component: Home,
			},
			{
				path: '/quiz/:id',
				name: 'Quiz',
				component: Quiz,
			},
			{
				path: '/:pathMatch(.*)*',
				name: 'NotFound',
				component: NotFound,
				meta: { title: 'Not Found' },
			},
		],
	});
}

export default createQuizRouter();
