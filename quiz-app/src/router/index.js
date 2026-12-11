import { createRouter, createWebHistory } from 'vue-router';
import Home from '@/views/Home.vue';
import Quiz from '@/components/Quiz.vue';
import NotFound from '@/views/NotFound.vue';
import { findQuiz } from '@/catalog';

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
				beforeEnter: (to) => findQuiz('en', to.params.id)
					? true
					: { name: 'NotFound', params: { pathMatch: to.path.slice(1).split('/') }, query: to.query },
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
