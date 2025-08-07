// comedy-show.js - Real-time comedy show with browser TTS

class ComedyShow {
    constructor() {
        this.audioEnabled = true;
        this.eventSource = null;
        this.voices = [];
        this.characterVoices = {};
        this.isRunning = false;
        
        this.initializeElements();
        this.initializeSpeech();
        this.attachEventListeners();
    }
    
    initializeElements() {
        this.startBtn = document.getElementById('startShow');
        this.audioBtn = document.getElementById('toggleAudio');
        this.voiceSelect = document.getElementById('voiceSelect');
        this.transcript = document.getElementById('transcript');
        this.speakerIndicator = document.getElementById('currentSpeaker');
        this.performanceStats = document.getElementById('performanceStats');
        this.jokeHistory = document.getElementById('jokeHistory');
    }
    
    initializeSpeech() {
        // Check if browser supports speech synthesis
        if ('speechSynthesis' in window) {
            // Load voices
            this.loadVoices();
            
            // Chrome needs this event to load voices
            if (speechSynthesis.onvoiceschanged !== undefined) {
                speechSynthesis.onvoiceschanged = () => this.loadVoices();
            }
        } else {
            console.warn('Speech synthesis not supported');
            this.audioEnabled = false;
            this.audioBtn.textContent = '🔇 Audio: Not Supported';
            this.audioBtn.disabled = true;
        }
    }
    
    loadVoices() {
        this.voices = window.speechSynthesis.getVoices();
        
        // Clear and populate voice selector
        this.voiceSelect.innerHTML = '<option value="auto">Auto-select voices</option>';
        this.voices.forEach((voice, index) => {
            const option = document.createElement('option');
            option.value = index;
            option.textContent = `${voice.name} (${voice.lang})`;
            this.voiceSelect.appendChild(option);
        });
        
        // Assign different voices to characters
        this.assignCharacterVoices();
    }
    
    assignCharacterVoices() {
        // Try to assign different voices to each character
        const englishVoices = this.voices.filter(v => v.lang.startsWith('en'));
        
        if (englishVoices.length >= 3) {
            // Ideal case: different voice for each character
            this.characterVoices = {
                'setup_bot': englishVoices[0],
                'punchline_bot': englishVoices[1],
                'compere': englishVoices[2],
                'narrator': englishVoices[0]
            };
        } else if (englishVoices.length >= 1) {
            // Fallback: use available English voice(s)
            this.characterVoices = {
                'setup_bot': englishVoices[0],
                'punchline_bot': englishVoices[englishVoices.length - 1],
                'compere': englishVoices[0],
                'narrator': englishVoices[0]
            };
        } else if (this.voices.length > 0) {
            // Last resort: use any available voice
            this.characterVoices = {
                'setup_bot': this.voices[0],
                'punchline_bot': this.voices[0],
                'compere': this.voices[0],
                'narrator': this.voices[0]
            };
        }
    }
    
    attachEventListeners() {
        this.startBtn.addEventListener('click', () => this.startShow());
        
        this.audioBtn.addEventListener('click', () => {
            this.audioEnabled = !this.audioEnabled;
            this.audioBtn.textContent = this.audioEnabled ? '🔊 Audio: ON' : '🔇 Audio: OFF';
        });
        
        this.voiceSelect.addEventListener('change', (e) => {
            if (e.target.value !== 'auto') {
                const voice = this.voices[parseInt(e.target.value)];
                // Use selected voice for all characters
                Object.keys(this.characterVoices).forEach(char => {
                    this.characterVoices[char] = voice;
                });
            } else {
                this.assignCharacterVoices();
            }
        });
    }
    
    async startShow() {
        if (this.isRunning) return;
        
        this.isRunning = true;
        this.startBtn.disabled = true;
        this.startBtn.textContent = '🎭 Show in Progress...';
        
        // Clear transcript
        this.transcript.innerHTML = '';
        this.jokeHistory.innerHTML = '';
        this.performanceStats.style.display = 'none';
        
        // Start the show on the server
        try {
            const response = await fetch('/start_show');
            const data = await response.json();
            
            if (data.status === 'started') {
                this.connectToStream();
            }
        } catch (error) {
            console.error('Failed to start show:', error);
            this.resetShow();
        }
    }
    
    connectToStream() {
        // Connect to server-sent events
        this.eventSource = new EventSource('/stream');
        
        this.eventSource.onmessage = (event) => {
            const data = JSON.parse(event.data);
            this.handleEvent(data);
        };
        
        this.eventSource.onerror = (error) => {
            console.error('Stream error:', error);
            this.eventSource.close();
            this.resetShow();
        };
    }
    
    handleEvent(event) {
        switch(event.type) {
            case 'show_start':
                this.addMessage('narrator', event.text);
                break;
                
            case 'speak':
                this.addMessage(event.character, event.text);
                this.speak(event.text, event.character);
                break;
                
            case 'thinking':
                this.updateSpeaker(event.character, event.text);
                break;
                
            case 'topic':
                this.addMessage('narrator', event.text);
                break;
                
            case 'pause':
                // Comedic timing pause
                setTimeout(() => {
                    this.addMessage('narrator', event.text);
                }, event.delay || 1000);
                break;
                
            case 'audience':
                this.playAudienceReaction(event.text);
                break;
                
            case 'joke_start':
                this.addMessage('narrator', event.text, 'joke-start');
                break;
                
            case 'history':
                this.addJokeHistory(event.text);
                break;
                
            case 'show_end':
                this.addMessage('narrator', event.text);
                this.performanceStats.style.display = 'block';
                break;
                
            case 'complete':
                this.resetShow();
                break;
                
            case 'heartbeat':
                // Keep connection alive
                break;
        }
    }
    
    addMessage(character, text, extraClass = '') {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${character} ${extraClass}`;
        
        const charDiv = document.createElement('div');
        charDiv.className = 'character';
        charDiv.textContent = this.getCharacterName(character);
        
        const textDiv = document.createElement('div');
        textDiv.className = 'text';
        textDiv.textContent = text;
        
        messageDiv.appendChild(charDiv);
        messageDiv.appendChild(textDiv);
        
        this.transcript.appendChild(messageDiv);
        
        // Auto-scroll to bottom
        this.transcript.scrollTop = this.transcript.scrollHeight;
        
        // Update speaker indicator
        this.updateSpeaker(character, this.getCharacterName(character));
    }
    
    updateSpeaker(character, text) {
        this.speakerIndicator.className = `speaker-indicator ${character}`;
        this.speakerIndicator.textContent = text;
    }
    
    getCharacterName(character) {
        const names = {
            'setup_bot': '🎭 Setup Bot',
            'punchline_bot': '🎪 Punchline Bot',
            'compere': '🎤 Compere',
            'narrator': '📝 Narrator'
        };
        return names[character] || character;
    }
    
    speak(text, character) {
        if (!this.audioEnabled || !window.speechSynthesis) return;
        
        // Cancel any ongoing speech
        window.speechSynthesis.cancel();
        
        const utterance = new SpeechSynthesisUtterance(text);
        
        // Set voice for character
        if (this.characterVoices[character]) {
            utterance.voice = this.characterVoices[character];
        }
        
        // Adjust speech parameters based on character
        switch(character) {
            case 'setup_bot':
                utterance.rate = 0.9;  // Slightly slower for setup
                utterance.pitch = 1.0;
                break;
            case 'punchline_bot':
                utterance.rate = 1.1;  // Faster for punchlines
                utterance.pitch = 1.2;
                break;
            case 'compere':
                utterance.rate = 1.0;
                utterance.pitch = 0.9;  // Deeper voice
                break;
            default:
                utterance.rate = 1.0;
                utterance.pitch = 1.0;
        }
        
        // Speak
        window.speechSynthesis.speak(utterance);
    }
    
    playAudienceReaction(reaction) {
        const reactionDiv = document.createElement('div');
        reactionDiv.className = 'audience-reaction';
        
        const reactions = {
            'applause': '👏👏👏',
            'laugh': '😂😂😂',
            'groan': '😑😑😑',
            'crickets': '🦗🦗🦗'
        };
        
        reactionDiv.textContent = reactions[reaction] || '👏';
        this.transcript.appendChild(reactionDiv);
        
        // Auto-scroll
        this.transcript.scrollTop = this.transcript.scrollHeight;
        
        // Speak audience reaction
        if (this.audioEnabled) {
            const sounds = {
                'applause': 'Yay! Bravo! Excellent!',
                'laugh': 'Ha ha ha ha ha!',
                'groan': 'Ohhhhh...',
                'crickets': '... ... ...'
            };
            
            const utterance = new SpeechSynthesisUtterance(sounds[reaction] || 'Clap clap clap');
            utterance.rate = 1.5;
            utterance.volume = 0.7;
            window.speechSynthesis.speak(utterance);
        }
        
        // Remove reaction after animation
        setTimeout(() => {
            reactionDiv.remove();
        }, 2000);
    }
    
    addJokeHistory(text) {
        const jokeDiv = document.createElement('div');
        jokeDiv.className = 'joke-summary';
        jokeDiv.textContent = text;
        this.jokeHistory.appendChild(jokeDiv);
    }
    
    resetShow() {
        this.isRunning = false;
        this.startBtn.disabled = false;
        this.startBtn.textContent = '🎪 Start Comedy Show';
        this.updateSpeaker('', '');
        
        if (this.eventSource) {
            this.eventSource.close();
            this.eventSource = null;
        }
    }
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    const show = new ComedyShow();
});