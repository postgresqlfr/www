---
title: "54.1. Formatage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Formatage</span><div class="supported-versions">Supported Versions: <a href="../18/source-format.html">18</a> / <strong>17</strong> / <a href="../16/source-format.html">16</a> / <a href="../15/source-format.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 54. Conventions de codage pour PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/source-format.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="error-message-reporting.html" title="54.2. Reporter les erreurs dans le serveur">54.2. Reporter les erreurs dans le serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.1\. Formatage { id="SOURCE-FORMAT" }

<div class="pgContent"><p>
   Le formatage du code source utilise un espacement de quatre colonnes
   pour les tabulations, avec préservation de celles-ci
   (c'est-à-dire que les tabulations ne sont pas converties en
   espaces). Chaque niveau logique d'indentation est une tabulation
   supplémentaire.
  </p><p>
   Les règles de disposition (positionnement des parenthèses, etc.) suivent
   les conventions BSD. En particulier, les accolades pour les blocs de
   contrôle <code class="literal">if</code>, <code class="literal">while</code>,
   <code class="literal">switch</code>, etc. ont leur propre ligne.
  </p><p>
   Limiter la longueur des lignes pour que le code soit lisible avec une
   fenêtre de 80 colonnes. (Cela ne signifie pas que vous ne devez jamais
   dépasser 80 colonnes. Par exemple, diviser un long message d'erreur en
   plusieurs morceaux arbitraires pour respecter la consigne des 80 colonnes
   ne sera probablement pas un grand gain en lisibilité.)
  </p><p>
   Pour maintenir un style de codage cohérent, ne pas utiliser les
   commentaires style C++ (<code class="literal">//</code>).
   <span class="application">pgindent</span> les remplacera par <code class="literal">/* ...
    */</code>.
  </p><p>
   Le style préféré pour les blocs multilignes de commentaires est :
   </p></div>

```sql
/*
 * le commentaire commence ici
 * et continue ici
 */
   
```

<div class="pgContent"><p>
   Notez que les blocs de commentaire commençant en colonne 1 seront préservés
   par <span class="application">pgindent</span>, mais qu'il déplacera (au niveau de
   la colonne) les blocs de commentaires indentés comme tout autre texte. Si
   vous voulez préserver les retours à la ligne dans un bloc indenté, ajoutez
   des tirets comme ceci :
   </p></div>

```sql
    /*----------
     * le commentaire commence ici
     * et continue ici
     *----------
     */
   
```

<div class="pgContent"><p>
  </p><p>
   Bien que les correctifs (patchs) soumis ne soient absolument pas tenus de
   suivre ces règles de formatage, il est recommandé de le faire. Le
   code est passé dans <span class="application">pgindent</span> avant la sortie de
   la prochaine version, donc il n'y a pas de raison de l'écrire avec une autre
   convention de formatage.
   Une bonne règle pour les correctifs est de <span class="quote">« <span class="quote">faire en sorte que le
    nouveau code ressemble au code existant qui l'entoure</span> »</span>.
  </p><p>
   Le répertoire <code class="filename">src/tools/editors</code> contient des fichiers d'exemples
   de configuration qui peuvent être employés avec les éditeurs <span class="productname">Emacs</span>,
   <span class="productname">xemacs</span> ou <span class="productname">vim</span>
   pour valider que le format du code écrit respecte ces conventions.
  </p><p>
   Si vous voulez exécuter <span class="application">pgindent</span> localement pour
   aider à rendre votre code plus proche du style du projet, voir le répertoire
   <code class="filename">src/tools/pgindent</code>.
  </p><p>
   Les outils de parcours de texte <span class="application">more</span> et
   <span class="application">less</span> peuvent être appelés de la manière
   suivante :
   </p><pre class="programlisting">more -x4
less -x4
   </pre><p>
   pour qu'ils affichent correctement les tabulations.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 54. Conventions de codage pour PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/source-format.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="error-message-reporting.html" title="54.2. Reporter les erreurs dans le serveur">54.2. Reporter les erreurs dans le serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/source-format.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/sources.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
