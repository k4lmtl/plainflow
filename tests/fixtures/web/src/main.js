import { sum, unused as renamed } from './math.js';
import Ui from "./ui";
import * as store from './store.ts';
import confetti from 'canvas-confetti';
// sum(1, 2) in a comment; clamp() too
const label = "store.load() in a string";
export function main() {
  Ui.render(sum(1, 2));
  store.save({});
}
