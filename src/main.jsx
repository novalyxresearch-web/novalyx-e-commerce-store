import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";

/* La page arrive déjà dessinée (pré-rendue au build) : React la reprend telle quelle (hydratation)
   au lieu de tout redessiner. Si la page est vide (test local), rendu classique. */
const root = document.getElementById("root");
const app = (
  <React.StrictMode>
    <App initialPath={window.location.pathname} />
  </React.StrictMode>
);
if (root.hasChildNodes()) ReactDOM.hydrateRoot(root, app);
else ReactDOM.createRoot(root).render(app);
