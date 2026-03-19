const https = require('https');

function fetchUrl(url) {
    return new Promise((resolve, reject) => {
        let req = https.get(url, {
            headers: {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        }, (res) => {
            let data = '';
            res.on('data', chunk => data += chunk);
            res.on('end', () => resolve(data));
        });
        req.on('error', reject);
    });
}

async function test() {
    // Test Lyrics.ovh
    try {
        let ovh = await fetchUrl('https://api.lyrics.ovh/v1/XXXTentacion/Jocelyn%20Flores');
        console.log("OVH Length: ", ovh.length);
        console.log(JSON.parse(ovh).lyrics ? "OVH Success!" : "OVH missing lyrics");
    } catch(e) {
        console.log("OVH Failed");
    }

    // Test LRCLIB
    try {
        let lrclib = await fetchUrl('https://lrclib.net/api/search?q=XXXTentacion%20Jocelyn%20Flores');
        console.log("LRCLIB Length", lrclib.length);
        let parsed = JSON.parse(lrclib);
        if (parsed.length > 0 && parsed[0].syncedLyrics) {
            console.log("LRCLIB Success!");
        } else if (parsed.length > 0 && parsed[0].plainLyrics) {
            console.log("LRCLIB Plain Success!");
        } else {
            console.log("LRCLIB missing lyrics");
        }
    } catch(e) {
        console.log("LRCLIB Failed", e.message);
    }

    // Test YouTube Video ID
    try {
        let yt = await fetchUrl('https://www.youtube.com/results?search_query=XXXTentacion+Jocelyn+Flores+audio');
        let match = yt.match(/"videoId":"(.*?)"/);
        if (match && match[1]) {
            console.log("YT ID Success:", match[1]);
        } else {
            console.log("YT ID Failed");
        }
    } catch(e) {
        console.log("YT Search Failed");
    }
}
test();
