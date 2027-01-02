// Turn a post title into the last part of its address.
export function slug(title) {
  return title.toLowerCase().replaceAll(" ", "-");
}
