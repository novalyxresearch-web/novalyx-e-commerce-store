/* Rendu des pages au moment du build : Google reçoit une vraie page HTML par adresse. */
import React from "react";
import { renderToString } from "react-dom/server";
import App, { getSeo, productSeo, pageUrl, parsePath, PRODUCTS, ROUTES, CONFIG, COAS, photoFor } from "./App.jsx";

export const render = (path) => renderToString(<App initialPath={path} />);
export { getSeo, productSeo, pageUrl, parsePath, PRODUCTS, ROUTES, CONFIG, COAS, photoFor };
