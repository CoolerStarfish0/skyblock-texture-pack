const download = document.querySelector('.download-button');
if (download) {
  download.addEventListener('click', (event) => {
    if (download.getAttribute('href').includes('SkyBlock-Texture-Pack-Preview.zip')) {
      // The Pages workflow publishes this file alongside the site after a successful build.
      download.setAttribute('aria-label', 'Download the latest generated texture preview ZIP');
    }
  });
}