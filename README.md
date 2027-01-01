# The Garden Library

A small pixel art game that asks someone on a date. He walks through a library in an old garden, gathers six lost pages, answers the question on each, puts the drawing on their backs together, and receives an invitation.

Everything is plain HTML, CSS and JavaScript with picture files. There is nothing to install and nothing to build to play it.

## Change the words

Open `js/content.js`. Every line he reads is there: the title, what your character says, the six notes and questions, the hints, the invitation, and the card after he says yes where he adds his note. Change the text between the quotes and save.

The notes and questions in the file are placeholder drafts. Rewrite them in your own voice.

## Change the puzzle picture

The drawing on the backs of the pages is `assets/puzzle.png`, 64 by 96 pixels. Replace it with your own picture of the same shape (2 wide by 3 tall) and it is cut into six pieces for you. Small pixel art stays crisp at any size.

## Change the music

The magical lofi is made live in the browser, so there is no music file. To use your own track, put an mp3 in `assets` and write its path in the `music` part of `js/content.js`.

## How his answers reach you

After he says yes, a card lets him add a note of his own and press "Send it to Daisy". His six answers and the note leave as one letter. How the letter travels depends on the `send` part of `js/content.js`. Fill in one of the two lines there.

- `accessKey`: the letter arrives in your inbox as an email, and he only presses the one button. The email is passed on by a free service called Web3Forms. Go to https://web3forms.com, type the email address the letters should go to, and a key is emailed to you. Paste that key between the quotes. Your address is not written anywhere in the game. His answers pass through that service on the way to you.
- `email`: no outside service. His own mail app opens with the letter written out and addressed to you, and he presses send there. Your address is written in the game's code, where anyone curious can read it.

With both lines left empty, the button opens his phone's share sheet or copies the letter, so he can paste it into a message to you.

If he leaves the card without sending, the red mailbox near the gate lets him post the letter later. If sending fails, he is told so and the letter is shown for him to copy.

Sending by email only works once the game is on a real web address such as GitHub Pages.

## The characters

He plays the pale tan sprout. You are the white daisy with the round glasses. Both are drawn in `art/tokens.py`.

## Try it on your computer

A browser will not load the game straight from the folder, so serve it:

    python3 -m http.server 8000

Then open http://localhost:8000.

## Put it on GitHub Pages

1. Create a repository and upload everything in this folder.
2. In the repository, open Settings, then Pages. Under "Build and deployment" choose "Deploy from a branch", pick `main` and the `/ (root)` folder, and save.
3. After a minute the game is live at the address shown there.

A Pages site can be opened by anyone who has the link, even when the repository is private, unless your GitHub plan offers private Pages.

## What is where

| File | What it holds |
| --- | --- |
| `index.html` | The page, and the cards that appear on top of the garden. |
| `css/style.css` | The look of the cards, buttons and text. |
| `js/content.js` | Every word he reads. The file to edit. |
| `js/main.js` | The story, from the title to the invitation. |
| `js/world.js` | Draws the garden, the lost pages, the bloom and the sparkles. |
| `js/chars.js` | The two characters: which frame to show when. |
| `js/send.js` | Sends his answers and his note to you. |
| `js/puzzle.js` | The puzzle. |
| `js/ui.js`, `js/controls.js`, `js/music.js` | Cards and speech, walking, and the music. |
| `js/data.js` | The map and sprite list. Written by `art/build.py`, not by hand. |
| `assets/` | The pictures: `sprites.png` (every drawing), `ground.png`, `top.png` (the leaves), `puzzle.png`, the small icons in `ui/`, and the font. |
| `art/` | Where the pictures come from. Not needed to play. |

## Redraw something

Each drawing is a grid of letters in `art/props.py` (small things), `art/big.py` (the arch, the tree, the leaves), `art/tokens.py` (the two characters) or `art/picture.py` (the puzzle picture). One letter is one pixel, and the letters are the colours listed at the top of `art/pix.py`. `art/scene.py` says where everything stands on the map.

After a change, rebuild the picture files (this needs Python with Pillow):

    python3 art/build.py

It also saves a picture of the whole map in `art/out/` so you can look before you play.
