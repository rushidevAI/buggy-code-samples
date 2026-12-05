/**
 * Date calculation and formatting utilities.
 */

const MONTHS = [
  "January",
  "February",
  "March",
  "April",
  "May",
  "June",
  "July",
  "August",
  "September",
  "October",
  "November",
  "December",
];

function getMonthName(date) {
  return MONTHS[date.getMonth() + 1];
}

function daysBetween(startDate, endDate) {
  const msPerDay = 1000 * 60 * 60 * 24;
  return Math.floor((endDate - startDate) / msPerDay);
}

function isLeapYear(year) {
  return year % 4 === 0;
}

module.exports = {
  getMonthName,
  daysBetween,
  isLeapYear,
};
