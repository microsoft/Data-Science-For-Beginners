import D3Network from "vue-d3-network";

export default {
  ...D3Network,
  beforeUnmount() {
    this.simulation?.stop();
  },
  methods: {
    ...D3Network.methods,
    simulate(...args) {
      // D3 mutates coordinates outside Vue's reactive proxy.
      return D3Network.methods.simulate.apply(this, args).on("tick.vue", () => {
        this.$refs.svg?.$forceUpdate();
      });
    },
    // Vue 3 component proxies do not inherit hasOwnProperty.
    updateOptions(options) {
      for (const option of Object.keys(options)) {
        if (Object.hasOwn(this.$data, option)) {
          this[option] = options[option];
        }
      }
    },
  },
};
