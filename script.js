// ============================================
// XXXTentacion Fan Site - Main Logic
// Spotify embeds + Dynamic album colors
// ============================================

// Spotify track IDs for songs (where available)
const SPOTIFY_TRACKS = {
    // 17
    "17|The Explanation": null,
    "17|Jocelyn Flores": "7CUMlTaFEtmyYTqxNNIhPA",
    "17|Depression & Obsession": "09d9aN8kcHbR7dGkFSU8Gx",
    "17|Everybody Dies in Their Nightmares": "1bKvYfpApoEZhk0k00ztsR",
    "17|Revenge": "5TEB0bMgIKZRV6LiX0PHJa",
    "17|Save Me": "3gxOkBKCEo6ZGnbJMCfEIb",
    "17|Dead Inside (Interlude)": null,
    "17|Fuck Love (feat. Trippie Redd)": "7kDUSpSOEBcqhJzD0MfRkv",
    "17|Carry On": "3IV2agA1k7J2beMpiouylq",
    "17|Orlando": "4k4x9iPH27bDqH1dYGEU9t",
    "17|Ayala (Outro)": "2TE2IgFbOEWnHvPsJTl6CK",
    // ?
    "?|Introduction (Instructions)": null,
    "?|ALONE, PART 3": "1yMjWbpFbcHdKE86KO12Hg",
    "?|Moonlight": "0JP9xo3adEtGSdUEISiszL",
    "?|SAD!": "3ee8Jmje8o58CHK66QFRzv",
    "?|the remedy for a broken heart": "1j4sVer5fWLHuCxkOvHdeU",
    "?|Floor 555": "1KjzPCIOcuyXMKwnVEDXvl",
    "?|NUMB": "3U6MmsfamBCpnHGhOZSJqe",
    "?|infinity (888)": "7m9yRfFKnberyAxrYOzbXO",
    "?|going down!": "5bVFRnGzDMPiDLsnGDy8mB",
    "?|Pain = BESTFRIEND": "72DfYUTMUHjUb8MKKbzU9f",
    "?|$$$ (feat. Matt Ox)": "3UH9gGeDBkl2lae3yDgSOa",
    "?|love yourself (interlude)": null,
    "?|SMASH! (feat. PnB Rock)": "0MXrMOxKxcFzYYBOiMlz7Y",
    "?|I don't even speak spanish lol": "2gYj9lubBqXFnRl1GQnYEH",
    "?|changes": "4wFZxrNL0RzknUqh7oKbSk",
    "?|Hope": "3YHFh0POq2g4vBkiLqWPKK",
    "?|schizophrenia": "727u7eGKkR0bSz0LGKMKsx",
    "?|before I close my eyes": "4FN1HGcAxbmC5PrMVMhLMa",
    // Skins
    "Skins|Introduction": null,
    "Skins|Guardian Angel": "3a5mV8HOT52fVfHObWWjxC",
    "Skins|Train Food": "7sa7vCdmS3M57gbtMwpMuT",
    "Skins|whoa (mind in awe)": "6PGoSes0D9eUDeeAafB2As",
    "Skins|BAD!": "2eLam8C3LxVLT2VFZcVdmb",
    "Skins|STARING AT THE SKY": "1PyfBzDGuBz1t3eCJSPbSk",
    "Skins|One Minute (feat. Kanye West)": "7jsYBTfquuLB6kvcVKliEv",
    "Skins|difference (interlude)": null,
    "Skins|wanna grow old (I won't let go)": null,
    "Skins|what are you so afraid of": "2BWpwLDkIXajsr6NjYCYxz",
    "Skins|I don't let go": null,
    // Bad Vibes Forever
    "Bad Vibes Forever|Introduction": null,
    "Bad Vibes Forever|Ex Bitch": "5QJFPXQ1eNmm5x5coVYTpP",
    "Bad Vibes Forever|Ugly": "0T0FJJEp684RiiNkiXYz5Y",
    "Bad Vibes Forever|bad vibes forever (feat. PnB Rock & Trippie Redd)": "1UzfGBsFGFosKDJz2AQp3i",
    "Bad Vibes Forever|School Shooters (feat. Lil Wayne)": "2XzKWxEkJwVGCwpFOOaHzf",
    "Bad Vibes Forever|I Changed Her Life (feat. Rick Ross)": "5LiNBk3XTMqUBeLDDYpmBr",
    "Bad Vibes Forever|Triumph": "0SIBvXMYF2S8L1FVGeBr2m",
    "Bad Vibes Forever|Limbo (feat. Killstation)": "6QBEzlUMabNWHrIoPMOi33",
    "Bad Vibes Forever|before I realize": null,
    "Bad Vibes Forever|Ecstasy (feat. Noah Cyrus)": "6BdCbslIyGKlwbhqmj1rAr",
    "Bad Vibes Forever|Kill My Vibe": "1N7SaMGBB1oWVPsHdS5lHg",
    "Bad Vibes Forever|Hot Gyal (feat. Mavado & Tory Lanez)": "1j0VXEhZiQvFaSLMbbYBOi",
    "Bad Vibes Forever|THE ONLY TIME I FEEL ALIVE": "0b9oA2Y5RKPaPem93r46Ag",
    "Bad Vibes Forever|Attention!": "6N7RiDVBqPC7EHBbsaLHfv",
    "Bad Vibes Forever|CHASE / glass shards": "2djxGOFIl7hgKlfGjf9GlS",
    "Bad Vibes Forever|Daemons (feat. Joey Bada$$ & Kemba)": "39jMNOgBnPMijzQORhfMiB",
    "Bad Vibes Forever|HEARTEATER": "4MuYilRGJBaMXnMEhaZgRg",
    "Bad Vibes Forever|wanna grow old (feat. Jimmy Levy)": null,
    "Bad Vibes Forever|NorthStar (Remix)": "5OtJpPAXvy3nyfSzMlBzGK",
    "Bad Vibes Forever|IT'S ALL FADING TO BLACK": "4TrraAsitHnH04sJGIPzGH",
    // Revenge
    "Revenge|King of the Dead": "4A6DPsEz0lMqaPMMLpfrPR",
    "Revenge|Garette's Revenge": "7i7MkGMCIatm0NjjXaeLMd",
    "Revenge|Revenge": "3KNVY4JnfPB9Rd7t3SCPWL",
    "Revenge|Looking for a Star": "6PUJjdgMM8MLhMMCe7WnOn",
};

// Album color as RGB for CSS custom properties
const ALBUM_COLORS = {
    "ice-hotel": "79, 195, 247",
    "mov1": "239, 83, 80",
    "mov2": "255, 167, 38",
    "mov3": "102, 187, 106",
    "revenge": "224, 64, 251",
    "17": "120, 144, 156",
    "question": "66, 165, 245",
    "skins": "239, 83, 80",
    "bvf": "171, 71, 188"
};

let currentAlbumIndex = -1;
let currentSongIndex = -1;
let isPlaying = false;
let isSeeking = false;
let currentDuration = 0;

// DOM
const albumNavInner = document.getElementById('albumNavInner');
const homeView = document.getElementById('homeView');
const albumGrid = document.getElementById('albumGrid');
const albumView = document.getElementById('albumView');
const backBtn = document.getElementById('backBtn');
const albumCover = document.getElementById('albumCover');
const albumTitle = document.getElementById('albumTitle');
const albumYear = document.getElementById('albumYear');
const albumTrackCount = document.getElementById('albumTrackCount');
const tracklist = document.getElementById('tracklist');
const playerPanel = document.getElementById('playerPanel');
const playerSongTitle = document.getElementById('playerSongTitle');
const playerAlbumName = document.getElementById('playerAlbumName');

const playBtn = document.getElementById('playBtn');
const prevBtn = document.getElementById('prevBtn');
const nextBtn = document.getElementById('nextBtn');
const progressBar = document.getElementById('progressBar');
const progressFill = document.getElementById('progressFill');
const progressDot = document.getElementById('progressDot');
const currentTimeEl = document.getElementById('currentTime');
const totalTimeEl = document.getElementById('totalTime');
const volumeSlider = document.getElementById('volumeSlider');

const lyricsContent = document.getElementById('lyricsContent');

let ytPlayer;
let progressInterval;
let isPlayerReady = false;
let pendingYoutubeId = '';

function init() {
    createParticles();
    renderAlbumTabs();
    
    // YouTube API script is loaded in index.html, it will call onYouTubeIframeAPIReady
    setupAudioPlayer();

    // Setup Back button
    backBtn.addEventListener('click', () => {
        albumView.classList.add('hidden');
        playerPanel.classList.add('hidden');
        homeView.classList.remove('hidden');
    });

    // Show Home View by default
    homeView.classList.remove('hidden');
    albumView.classList.add('hidden');
    playerPanel.classList.add('hidden');
}

// YouTube API Callback
window.onYouTubeIframeAPIReady = function() {
    const playerVars = {
        'playsinline': 1,
        'controls': 0,
        'disablekb': 1,
        'rel': 0
    };
    if (window.location.protocol.startsWith('http')) {
        playerVars.origin = window.location.origin;
    }

    ytPlayer = new YT.Player('ytPlayer', {
        height: '1',
        width: '1',
        videoId: '', // Initial empty video
        playerVars,
        events: {
            'onReady': onPlayerReady,
            'onStateChange': onPlayerStateChange,
            'onError': onPlayerError
        }
    });
};

function onPlayerReady(event) {
    isPlayerReady = true;
    if (ytPlayer && ytPlayer.setVolume) {
        ytPlayer.setVolume(volumeSlider.value * 100);
    }
    if (ytPlayer && ytPlayer.unMute) {
        ytPlayer.unMute();
    }
    if (pendingYoutubeId && ytPlayer && ytPlayer.loadVideoById) {
        ytPlayer.loadVideoById(pendingYoutubeId);
        if (ytPlayer.playVideo) ytPlayer.playVideo();
        pendingYoutubeId = '';
        isPlaying = true;
        updatePlayBtn();
    }
}

function onPlayerStateChange(event) {
    if (event.data == YT.PlayerState.PLAYING) {
        isPlaying = true;
        updatePlayBtn();
        startProgressTimer();
    } else if (event.data == YT.PlayerState.PAUSED) {
        isPlaying = false;
        updatePlayBtn();
        stopProgressTimer();
    } else if (event.data == YT.PlayerState.ENDED) {
        isPlaying = false;
        updatePlayBtn();
        stopProgressTimer();
        nextSong();
    } else if (event.data == YT.PlayerState.CUED) {
        // Some environments cue first; force playback.
        if (ytPlayer && ytPlayer.playVideo) ytPlayer.playVideo();
    }
}

function onPlayerError(event) {
    console.error('YouTube Player Error:', event.data);
    isPlaying = false;
    updatePlayBtn();
    const album = ALBUMS[currentAlbumIndex];
    const song = album && album.songs ? album.songs[currentSongIndex] : null;
    if (song && song.youtubeId) {
        const link = `https://www.youtube.com/watch?v=${song.youtubeId}`;
        lyricsContent.textContent = `${normalizeLyrics(song.lyrics)}\n\nPlayback error (${event.data}). Open on YouTube: ${link}`;
    }
}

function playYoutubeSong(youtubeId) {
    if (!youtubeId) return;
    if (ytPlayer && ytPlayer.loadVideoById && isPlayerReady) {
        ytPlayer.loadVideoById(youtubeId);
        if (ytPlayer.unMute) ytPlayer.unMute();
        if (ytPlayer.setVolume) ytPlayer.setVolume(volumeSlider.value * 100);
        if (ytPlayer.playVideo) ytPlayer.playVideo();
        isPlaying = true;
        updatePlayBtn();
        return;
    }

    pendingYoutubeId = youtubeId;
    let retries = 0;
    const maxRetries = 20;
    const checkReady = setInterval(() => {
        retries += 1;
        if (ytPlayer && ytPlayer.loadVideoById && isPlayerReady) {
            ytPlayer.loadVideoById(pendingYoutubeId);
            if (ytPlayer.unMute) ytPlayer.unMute();
            if (ytPlayer.setVolume) ytPlayer.setVolume(volumeSlider.value * 100);
            if (ytPlayer.playVideo) ytPlayer.playVideo();
            pendingYoutubeId = '';
            isPlaying = true;
            updatePlayBtn();
            clearInterval(checkReady);
        } else if (retries >= maxRetries) {
            clearInterval(checkReady);
            console.warn('YouTube player is not ready yet.');
        }
    }, 300);
}

function normalizeLyrics(rawLyrics) {
    const text = String(rawLyrics ?? '');
    // Some imported data stores escaped newlines as literal "\n".
    return text
        .replace(/\\r\\n/g, '\n')
        .replace(/\\n/g, '\n')
        .replace(/\\r/g, '\n');
}

function startProgressTimer() {
    stopProgressTimer();
    progressInterval = setInterval(updateProgress, 500);
}

function stopProgressTimer() {
    if (progressInterval) clearInterval(progressInterval);
}

function updateProgress() {
    if (!ytPlayer || !ytPlayer.getDuration || isSeeking) return;
    
    const curr = ytPlayer.getCurrentTime();
    const total = ytPlayer.getDuration();
    
    if (total > 0) {
        const pct = (curr / total) * 100;
        progressFill.style.width = pct + '%';
        progressDot.style.left = pct + '%';
        currentTimeEl.textContent = formatTime(curr);
        totalTimeEl.textContent = formatTime(total);
    }
}

function createParticles() {
// ... existing code ...
    const c = document.getElementById('particles');
    for (let i = 0; i < 12; i++) {
        const p = document.createElement('div');
        p.classList.add('particle');
        const sz = Math.random() * 200 + 50;
        p.style.width = sz + 'px'; p.style.height = sz + 'px';
        p.style.left = Math.random() * 100 + '%';
        p.style.animationDuration = (Math.random() * 15 + 10) + 's';
        p.style.animationDelay = (Math.random() * 10) + 's';
        c.appendChild(p);
    }
}

function setAlbumColor(albumId) {
    const rgb = ALBUM_COLORS[albumId] || "124, 58, 237";
    document.documentElement.style.setProperty('--album-color', rgb);
}

function renderAlbumTabs() {
    // Generate grid cards
    albumGrid.innerHTML = '';
    ALBUMS.forEach((album, i) => {
        const card = document.createElement('div');
        card.classList.add('album-card');
        card.innerHTML = `
            <div class="album-card-img-wrap">
                <img src="${album.cover}" alt="${album.name}" class="album-card-img">
            </div>
            <h4 class="album-card-title">${album.name}</h4>
            <p class="album-card-year">${album.year}</p>
        `;
        card.addEventListener('click', () => selectAlbum(i));
        albumGrid.appendChild(card);
    });
}

function selectAlbum(index) {
    currentAlbumIndex = index;
    currentSongIndex = -1;
    const album = ALBUMS[index];

    // Set dynamic color
    setAlbumColor(album.id);

    // Show album view
    homeView.classList.add('hidden');
    albumView.classList.remove('hidden');
    playerPanel.classList.add('hidden');

    // Album info
    albumCover.src = album.cover;
    albumCover.alt = album.name + ' Cover';
    albumTitle.textContent = album.name;
    albumYear.textContent = album.year;
    albumTrackCount.textContent = album.songs.length + ' tracks';


    renderTracklist(album);
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function renderTracklist(album) {
    tracklist.innerHTML = '';
    album.songs.forEach((song, i) => {
        const item = document.createElement('div');
        item.classList.add('track-item');
        item.innerHTML = `
            <span class="track-num">${i + 1}</span>
            <span class="track-name">${song.title}</span>
            <span class="track-duration">${song.duration}</span>
        `;
        item.addEventListener('click', () => selectSong(i));
        tracklist.appendChild(item);
    });
}

function selectSong(index) {
    if (currentAlbumIndex < 0) return;
    currentSongIndex = index;
    const album = ALBUMS[currentAlbumIndex];
    const song = album.songs[index];

    // Active track
    document.querySelectorAll('.track-item').forEach((t, i) => t.classList.toggle('active', i === index));

    // Show player
    playerPanel.classList.remove('hidden');
    playerPanel.style.animation = 'none';
    playerPanel.offsetHeight;
    playerPanel.style.animation = 'slideInRight 0.4s ease';

    // Song info
    playerSongTitle.textContent = song.title;
    playerAlbumName.textContent = album.name + ' (' + album.year + ')';

    // YouTube Player
    if (song.youtubeId) {
        playYoutubeSong(song.youtubeId);
    } else {
        console.warn(`YouTube ID missing for "${song.title}"`);
    }

    // Lyrics
    lyricsContent.style.opacity = '0';
    setTimeout(() => {
        lyricsContent.textContent = normalizeLyrics(song.lyrics);
        lyricsContent.style.opacity = '1';
        lyricsContent.style.transition = 'opacity 0.4s ease';
    }, 200);
}

// ==== Audio Player Setup ====
function setupAudioPlayer() {
    // Play / Pause toggle
    playBtn.addEventListener('click', () => {
        if (!ytPlayer || !ytPlayer.getPlayerState) return;
        const state = ytPlayer.getPlayerState();
        if (state === YT.PlayerState.PLAYING) {
            ytPlayer.pauseVideo();
        } else {
            ytPlayer.playVideo();
        }
    });

    nextBtn.addEventListener('click', () => {
        nextSong();
    });

    prevBtn.addEventListener('click', () => {
        prevSong();
    });

    // Volume
    volumeSlider.addEventListener('input', (e) => {
        if (ytPlayer && ytPlayer.setVolume) {
            ytPlayer.setVolume(e.target.value * 100);
        }
    });

    // Handle seeking on progress bar
    progressBar.addEventListener('mousedown', () => { isSeeking = true; });
    window.addEventListener('mouseup', () => { 
        if (isSeeking) {
            setTimeout(() => { isSeeking = false; }, 100); 
        }
    });

    progressBar.addEventListener('click', (e) => {
        if (!ytPlayer || !ytPlayer.getDuration) return;
        const rect = progressBar.getBoundingClientRect();
        const pos = (e.clientX - rect.left) / rect.width;
        const total = ytPlayer.getDuration();
        if (total > 0) {
            const seekPos = pos * total;
            ytPlayer.seekTo(seekPos, true);
            // Visual update
            progressFill.style.width = (pos * 100) + '%';
            progressDot.style.left = (pos * 100) + '%';
            currentTimeEl.textContent = formatTime(seekPos);
        }
    });
}

function nextSong() {
    if (currentAlbumIndex < 0) return;
    const album = ALBUMS[currentAlbumIndex];
    selectSong((currentSongIndex + 1) % album.songs.length);
}

function prevSong() {
    if (currentAlbumIndex < 0) return;
    const album = ALBUMS[currentAlbumIndex];
    selectSong((currentSongIndex - 1 + album.songs.length) % album.songs.length);
}

function updatePlayBtn() {
    const iconPlay = playBtn.querySelector('.icon-play');
    const iconPause = playBtn.querySelector('.icon-pause');
    if (isPlaying) {
        iconPlay.classList.add('hidden');
        iconPause.classList.remove('hidden');
    } else {
        iconPlay.classList.remove('hidden');
        iconPause.classList.add('hidden');
    }
}

function formatTime(sec) {
    if (isNaN(sec)) return "0:00";
    const minutes = Math.floor(sec / 60);
    const seconds = Math.floor(sec % 60);
    return minutes + ":" + (seconds < 10 ? "0" : "") + seconds;
}

document.addEventListener('DOMContentLoaded', init);
