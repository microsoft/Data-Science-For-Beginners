<template>
<div>
  <div v-for="(q, group) in questions[currLocale]" :key="group">
     
      <router-link
        v-for="quiz in q.quizzes"
        :key="quiz.id"
        :to="{ name: 'Quiz', params: { id: quiz.id }, query: { loc: currLocale } }"
        class="link"
      >
        {{ quiz.title }}
      </router-link>
   
  </div>
  </div>
</template>

<script>
import messages from "@/assets/translations";

export default {
  name: "Home",
  computed: {
    questions() {
      return messages;
    },
    currLocale() {
      return this.$i18n.locale;
    }
  },
};
</script>