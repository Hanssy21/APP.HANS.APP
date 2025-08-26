<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const skaters = ref([]);
const newSkater = ref({ nombre: "", edad: "", estilo: "" });

// Cargar lista de skaters al iniciar
const getSkaters = async () => {
  try {
    let res = await axios.get("http://127.0.0.1:8000/api/skaters/");
    skaters.value = res.data;
  } catch (err) {
    console.error(err);
  }
};

// Crear un nuevo skater
const addSkater = async () => {
  try {
    await axios.post("http://127.0.0.1:8000/api/skaters/", newSkater.value);
    newSkater.value = { nombre: "", edad: "", estilo: "" };
    getSkaters();
  } catch (err) {
    console.error(err);
  }
};

onMounted(() => {
  getSkaters();
});
</script>

<template>
  <div class="container">
    <h1>🏂 Skaters App</h1>

    <form @submit.prevent="addSkater">
      <input v-model="newSkater.nombre" placeholder="Nombre" />
      <input v-model="newSkater.edad" type="number" placeholder="Edad" />
      <input v-model="newSkater.estilo" placeholder="Estilo" />
      <button type="submit">Agregar</button>
    </form>

    <ul>
      <li v-for="sk in skaters" :key="sk.id">
        {{ sk.nombre }} - {{ sk.edad }} años - {{ sk.estilo }}
      </li>
    </ul>
  </div>
</template>

<style>
.container {
  max-width: 600px;
  margin: auto;
  font-family: Arial, sans-serif;
}
input {
  margin: 5px;
  padding: 8px;
}
button {
  padding: 8px 12px;
  cursor: pointer;
}
</style>


<style scoped></style>
