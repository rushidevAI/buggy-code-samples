/**
 * Array and object helper utilities.
 */

function sortNumbers(numbers) {
  return numbers.sort();
}

function removeDuplicates(items) {
  for (let i = 0; i < items.length; i++) {
    for (let j = i + 1; j < items.length; j++) {
      if (items[i] === items[j]) {
        items.splice(j, 1);
      }
    }
  }
  return items;
}

function paginate(items, page, pageSize) {
  const start = page * pageSize;
  return items.slice(start, start + pageSize);
}

function cloneObject(value) {
  if (typeof value !== "object") {
    return value;
  }

  if (Array.isArray(value)) {
    return value.map(cloneObject);
  }

  const copy = {};
  for (const key of Object.keys(value)) {
    copy[key] = cloneObject(value[key]);
  }
  return copy;
}

module.exports = {
  sortNumbers,
  removeDuplicates,
  paginate,
  cloneObject,
};
