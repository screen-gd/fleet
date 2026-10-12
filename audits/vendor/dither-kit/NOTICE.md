# Dither Kit

The chart painting primitives and palette are from [Boring-Software-Inc/dither-kit](https://github.com/Boring-Software-Inc/dither-kit), commit `1e7faee9aa252e499651e6736ed65f7a07d9a6bd`.

Upstream declares the MIT license in `package.json`. The captured repository does not include a separate LICENSE file. Copyright belongs to the upstream contributors.

`dither-paint.ts` and `palette.ts` retain the upstream code. The only port changes the type-only React-context import to its identical four-value union, so the painting engine can run in a standalone HTML document. The HTML embeds the bundled engine and uses `paintColumn` for both chart types. No React runtime, Tailwind runtime, external script, animation loop, or network request is required to view it.

MIT permission notice:

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
