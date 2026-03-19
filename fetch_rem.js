const https = require('https');
const fs = require('fs');

const covers = {
    'question': 'https://i.scdn.co/image/ab67616d0000b2730b207e78438db1a38a9d18b3',
    'revenge': 'https://i.scdn.co/image/ab67616d0000b273b4001b6af53c30620ed1a34b',
    'ice-hotel': 'https://i1.sndcdn.com/artworks-000078860714-kmtf7j-t780x780.jpg',
    'members-only': 'https://i.scdn.co/image/ab67616d0000b273645dcda1b38f1e19b27da917'
};

if (!fs.existsSync('img')) {
    fs.mkdirSync('img');
}

Object.entries(covers).forEach(([id, url]) => {
    https.get(url, (res) => {
        if (res.statusCode === 200) {
            const file = fs.createWriteStream(`img/${id}.jpg`);
            res.pipe(file);
            file.on('finish', () => {
                file.close();
                console.log(`Downloaded ${id}`);
            });
        } else {
            console.log(`Failed to download ${id}: ${res.statusCode}`);
        }
    }).on('error', (err) => {
        console.log(`Error downloading ${id}: ${err.message}`);
    });
});
