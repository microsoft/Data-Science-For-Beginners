import D3Network from "vue-d3-network";
import { markRaw, toRaw } from "vue";

export default {
  ...D3Network,
  beforeUnmount() {
    this.simulation?.stop();
  },
  methods: {
    ...D3Network.methods,
    buildNodes(nodes) {
      // D3 owns mutable coordinates; never mutate the reactive input graph.
      D3Network.methods.buildNodes.call(this, nodes.map((node) => markRaw({ ...node })));
      this.nodes = markRaw(toRaw(this.nodes));
    },
    buildLinks(links) {
      return markRaw(D3Network.methods.buildLinks.call(this, links.map((link) => markRaw({ ...link }))));
    },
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
