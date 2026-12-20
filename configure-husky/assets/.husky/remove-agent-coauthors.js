const { readFileSync, writeFileSync } = require('node:fs');
const { spawnSync } = require('node:child_process');

const googleAgentEmails = new Set([
  'gemini@google.com',
  'gemini-cli@google.com',
  'gemini-code-assist@google.com',
  'google-code-assist@google.com',
  'antigravity@google.com',
]);

function parseTrailer(line) {
  const match = line.match(/^([A-Za-z0-9-]+):\s*(.*)$/);
  if (!match) {
    throw new Error(`Unrecognized trailer returned by Git: ${line}`);
  }

  return { token: match[1], value: match[2] };
}

function isAgentCoauthor(value) {
  const match = value.match(/^(.*?)\s*<([^<>]+)>\s*$/);
  const name = (match ? match[1] : value).trim().replace(/\s+/g, ' ').toLowerCase();
  const email = match ? match[2].trim().toLowerCase() : '';
  const normalizedName = name.replace(/-/g, ' ');

  if (email === 'junie@jetbrains.com' || /^(junie|junie ai|junie agent)$/.test(normalizedName)) {
    return true;
  }

  if (
    email === 'noreply@anthropic.com' ||
    email === 'claude@anthropic.com' ||
    /^(claude|anthropic claude|claude code|claude code cli)$/.test(normalizedName) ||
    /^claude (?:sonnet|opus|haiku|\d+(?:\.\d+)*)(?: (?:sonnet|opus|haiku|\d+(?:\.\d+)*))*$/.test(
      normalizedName,
    )
  ) {
    return true;
  }

  const isExistingAgent =
    email === 'codex@openai.com' ||
    email === 'codex@users.noreply.github.com' ||
    /^(codex|openai codex|codex cli|openai codex cli)$/.test(normalizedName);
  if (isExistingAgent) {
    return true;
  }

  const isGoogleAgentName =
    /^(?:google )?(?:gemini(?: cli| code assist)?|code assist|antigravity(?: agent| cli)?)$/.test(
      normalizedName,
    );
  const isGoogleModelName = /^(?:google )?gemini \d+(?:\.\d+)*(?: .+)?$/.test(normalizedName);

  return googleAgentEmails.has(email) || isGoogleAgentName || isGoogleModelName;
}

function removeAgentCoauthors(message, cwd = process.cwd()) {
  const result = spawnSync('git', ['interpret-trailers', '--parse'], {
    cwd,
    encoding: 'utf8',
    input: message,
  });

  if (result.error) {
    throw result.error;
  }
  if (result.status !== 0) {
    throw new Error(result.stderr.trim() || 'Git could not parse commit trailers.');
  }

  const trailers = result.stdout.split('\n').filter(Boolean).map(parseTrailer);
  const lines = message.split('\n');
  const trailerLineIndexes = new Array(trailers.length);
  let lineIndex = lines.length - 1;

  while (lineIndex >= 0 && lines[lineIndex].trim() === '') {
    lineIndex -= 1;
  }

  for (let trailerIndex = trailers.length - 1; trailerIndex >= 0; trailerIndex -= 1) {
    let found = false;
    while (lineIndex >= 0) {
      const line = lines[lineIndex].replace(/\r$/, '');
      const rawTrailer = line.match(/^([A-Za-z0-9-]+):\s*(.*)$/);

      if (
        rawTrailer &&
        rawTrailer[1].toLowerCase() === trailers[trailerIndex].token.toLowerCase()
      ) {
        trailerLineIndexes[trailerIndex] = lineIndex;
        lineIndex -= 1;
        found = true;
        break;
      }

      if (/^[\t ]/.test(line)) {
        lineIndex -= 1;
        continue;
      }

      throw new Error('Git trailer parsing did not match the commit message.');
    }

    if (!found) {
      throw new Error('Git trailer parsing did not match the commit message.');
    }
  }

  const linesToRemove = new Set();
  trailers.forEach((trailer, index) => {
    if (trailer.token.toLowerCase() !== 'co-authored-by' || !isAgentCoauthor(trailer.value)) {
      return;
    }

    const headerIndex = trailerLineIndexes[index];
    linesToRemove.add(headerIndex);
    for (
      let continuationIndex = headerIndex + 1;
      continuationIndex < lines.length;
      continuationIndex += 1
    ) {
      if (!/^[\t ]/.test(lines[continuationIndex])) {
        break;
      }
      linesToRemove.add(continuationIndex);
    }
  });

  if (linesToRemove.size === 0) {
    return message;
  }

  return lines.filter((_, index) => !linesToRemove.has(index)).join('\n');
}

if (require.main === module) {
  const messageFile = process.argv[2];
  if (!messageFile) {
    process.stderr.write('Usage: node remove-agent-coauthors.js <commit-message-file>\n');
    process.exitCode = 1;
  } else {
    try {
      const message = readFileSync(messageFile, 'utf8');
      const filteredMessage = removeAgentCoauthors(message);
      if (filteredMessage !== message) {
        writeFileSync(messageFile, filteredMessage);
      }
    } catch (error) {
      process.stderr.write(`${error.message}\n`);
      process.exitCode = 1;
    }
  }
}

module.exports = { removeAgentCoauthors };
