#!/bin/bash
# Instala as skills do HyperFrames que o time usa (vêm da HeyGen, licença Apache-2.0, não ficam no repositório).
# As skills próprias do time (editar-video-delivery e senior-copywriter-alimenticio) já estão em .claude/skills/
# e o Claude Code carrega sozinho ao abrir esta pasta.
# Uso: bash ferramentas/instalar_skills.sh   (depois reinicie o Claude Code)
set -e
npx --yes hyperframes@0.8.212 skills update hyperframes hyperframes-cli hyperframes-registry media-use
npx --yes hyperframes@0.8.212 skills check
