<template>
  <div>
    <p>Sorry, wrong number!</p>
    <router-link :to="{ name: 'home', query: { loc: $i18n.locale } }">Choose a quiz</router-link>
  </div>
</template>