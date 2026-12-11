<template>
  <div v-if="selected" class="card">
    <h1>{{ selected.quiz.title }}</h1>
    <p v-if="complete" class="message complete" role="status">{{ selected.group.complete }}</p>
    <template v-else>
      <p v-if="error" class="error" role="alert">{{ selected.group.error }}</p>
      <h2>{{ question.questionText }}</h2>
      <div>
        <button
          v-for="(option, index) in question.answerOptions"
          :key="index"
          class="btn ans-btn"
          @click="handleAnswerClick(option.isCorrect)"
        >
          {{ option.answerText }}
        </button>
      </div>
    </template>
  </div>
  <NotFound v-else />
</template>

<script>
import { findQuiz } from '@/catalog';
import NotFound from '@/views/NotFound.vue';

export default {
  name: 'Quiz',
  components: { NotFound },
  data() {
    return { currentQuestion: 0, complete: false, error: false };
  },
  computed: {
    selected() {
      return findQuiz(this.$i18n.locale, this.$route.params.id);
    },
    question() {
      return this.selected?.quiz.quiz[this.currentQuestion];
    },
  },
  methods: {
    handleAnswerClick(isCorrect) {
      if (this.complete || !this.selected) return;
      this.error = isCorrect !== 'true';
      if (this.error) return;
      if (this.currentQuestion + 1 < this.selected.quiz.quiz.length) {
        this.currentQuestion++;
      } else {
        this.complete = true;
      }
    },
  },
};
</script>
