// Pencarian mata kuliah pada halaman profil mahasiswa
document.addEventListener('DOMContentLoaded', function () {
  const searchInput = document.getElementById('searchCourse');
  const table = document.getElementById('courseTable');
  if (!searchInput || !table) return;
  searchInput.addEventListener('input', function () {
    const keyword = this.value.toLowerCase().trim();
    table.querySelectorAll('tbody tr').forEach(function (row) {
      row.hidden = !row.textContent.toLowerCase().includes(keyword);
    });
  });
});
