// ─────────────────────────────────────────────────────────────
//  EVERYTHING HE READS LIVES IN THIS FILE.
//  Change the words between the quotes and save. Nothing else needs to change.
//  The notes below are placeholder drafts, so rewrite them in your own voice.
// ─────────────────────────────────────────────────────────────

export const CONTENT = {
  title: 'The Garden Library',
  subtitle: 'A small story, made just for you',
  enterLabel: 'Enter the garden',

  herName: 'Daisy',      // the name shown when your character speaks
  hisName: '',           // optional: his name, used in the invitation greeting

  // What your character says when he first walks in. One line per tap.
  intro: [
    'You found it. I was hoping you would.',
    'This is my favourite place. But the wind came through this morning and carried off the pages of a very important book.',
    'There are six of them, glowing somewhere in the garden. Will you help me gather them?',
    'Each one has a little note from me, and a question only you can answer.',
  ],

  // The six lost pages. Each has a note from you, a question for him,
  // and a hint your character gives when he asks for help.
  pages: [
    {
      id: 'day',
      note: 'I like how time slows down when I am with you.',
      question: 'If we had a whole free day and no plans, what would make it perfect for you?',
      placeholder: 'A perfect day would be…',
      hint: 'I saw one flutter down by the fallen stones, near where you came in.',
    },
    {
      id: 'food',
      note: 'Sharing food with you is one of my favourite things.',
      question: 'What could you happily eat any day of the week? And is there anything you cannot stand?',
      placeholder: 'I could always eat…',
      hint: 'One landed by the bookshelves on the west side, under the old arch.',
    },
    {
      id: 'place',
      note: 'Anywhere feels like somewhere when you are there.',
      question: 'Are you happier somewhere cosy and quiet, or out wandering somewhere new?',
      placeholder: 'I am happiest…',
      hint: 'Look between the roots of the great tree, on the left.',
    },
    {
      id: 'new',
      note: 'I want to be there for some of your firsts.',
      question: 'What is something you have always wanted to try, but have not yet?',
      placeholder: 'I have always wanted to…',
      hint: 'There is one resting by the roots on the right side of the tree.',
    },
    {
      id: 'time',
      note: 'I wonder what your favourite hour of the day looks like.',
      question: 'When do you feel most like yourself: slow mornings, golden afternoons, or late nights?',
      placeholder: 'I feel most like myself…',
      hint: 'I think the east arch caught one. Try the shelves over there.',
    },
    {
      id: 'care',
      note: 'I notice the little things about you, and I want to know more of them.',
      question: 'What is one small thing that always makes you feel cared for?',
      placeholder: 'I feel cared for when…',
      hint: 'Follow the music. One is hiding near the gramophone.',
    },
  ],

  // Things your character says when he talks to her while exploring.
  herLines: [
    'Take your time. The garden is not going anywhere.',
    'I come here when I want to feel warm.',
    'I am glad it is you helping me.',
  ],
  herAllFound: 'That is all six! Bring them to the big book under the tree. I think they belong together.',
  herAfterYes: 'I am so happy you said yes.',
  lecternNotReady: 'The book is still missing pages. They should be glowing somewhere nearby.',
  mailboxEmpty: 'It is empty for now. I think it is waiting for a letter.',

  // The puzzle. To use your own drawing, replace assets/puzzle.png, or put another picture in assets
  // and write its path here. Pixel art stays crisp at any size.
  // A tall picture (2 wide by 3 tall) fits best.
  puzzle: {
    image: 'assets/puzzle.png',
    title: 'Turn the pages over',
    caption: 'There is a drawing on the back. Put the pieces where they belong.',
  },

  // The invitation he receives when the puzzle is complete.
  invitation: {
    greeting: 'For you',
    heading: 'Will you go on a date with me?',
    body: 'I read every one of your answers, and I would love to plan a day around them.',
    yesLabel: 'Yes, I would love to',
    signature: 'Daisy',
  },

  // What he sees after saying yes: a place to add a note of his own, and the button that sends everything to you.
  afterYes: {
    heading: 'It is a date',
    body: 'Your answers are ready to fly to me. Add a note of your own first, if you like.',
    noteLabel: 'A note from you',
    notePlaceholder: 'Anything you want to tell me...',
    sendLabel: 'Send it to Daisy',
    sending: 'Sending...',
    sent: 'Sent. Your letter is on its way to Daisy.',
    mailApp: 'Your mail app should open with the letter written out. Press send there.',
    shared: 'Thank you.',
    copied: 'Copied. Paste it into a message to Daisy.',
    manual: 'Copy the letter below and send it to Daisy.',
    failed: 'It did not go through. Try again, or copy the letter below and send it to Daisy yourself.',
    stayLabel: 'Stay in the garden a while',
    later: 'The red mailbox by the gate will take your letter whenever you are ready.',
    shareIntro: 'My answers from the Garden Library:',
    noteIntro: 'And a note from me:',
  },

  // How his answers and his note reach you. Fill in ONE of the two.
  //   accessKey: he presses one button and the letter arrives in your inbox as an email.
  //              Get a free key at https://web3forms.com (type your email there and the key is
  //              emailed to you), then paste it between the quotes.
  //   email:     no outside service. His own mail app opens with the letter written out and
  //              addressed to this address, and he presses send there. Anyone who reads the
  //              page's code can see the address.
  // With both left empty, the button lets him share or copy the letter instead.
  send: {
    accessKey: 'b2f9652d-a18e-48e9-b179-32985072dda3',
    email: '',
    subject: 'A letter from the Garden Library',
  },

  // Background music. Leave file as null to use the built-in magical lofi.
  // To use your own track, put an mp3 in assets and write: file: 'assets/lofi.mp3'
  music: {
    file: null,
    volume: 0.85,
  },
};
