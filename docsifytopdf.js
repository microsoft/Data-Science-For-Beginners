module.exports = {
	contents: ['docs/_sidebar.md'], // shared with the Docsify site's English lesson navigation
	publicBaseUrl: 'https://github.com/microsoft/Data-Science-For-Beginners/blob/main/',
	pathToPublic: 'pdf/readme.pdf', // path where pdf will stored
	pdfOptions: {
		margin: { top: '100px', right: '60px', bottom: '100px', left: '60px' }
	}, // https://pptr.dev/api/puppeteer.pdfoptions
	removeTemp: true, // remove generated .md and .html or not
	emulateMedia: 'print', // https://pptr.dev/api/puppeteer.page.emulatemediatype
};
