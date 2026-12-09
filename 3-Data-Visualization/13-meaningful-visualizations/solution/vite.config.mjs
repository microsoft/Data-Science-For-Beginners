import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

export default defineConfig({
  base: "./",
  resolve: {
    // vue-d3-network ships Vue 2 render functions.
    alias: { vue: "@vue/compat" },
  },
  plugins: [
    vue({
      template: { compilerOptions: { compatConfig: { MODE: 2 } } },
    }),
  ],
});
