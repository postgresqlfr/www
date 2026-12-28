---
title: "55.8. Champs des messages d'erreur et de notification"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Champs des messages d'erreur et de notification</span><div class="supported-versions">Supported Versions: <a href="../18/protocol-error-fields.html">18</a> / <a href="../17/protocol-error-fields.html">17</a> / <a href="../16/protocol-error-fields.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="protocol-message-formats.html" title="55.7. Formats de message"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 55.7. Formats de message</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/protocol-error-fields.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-logicalrep-message-formats.html" title="55.9. Formats des messages de la réplication logique">55.9. Formats des messages de la réplication logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 55\.8\. Champs des messages d'erreur et de notification { id="PROTOCOL-ERROR-FIELDS" }

<div class="pgContent"><p>
   Cette section décrit les champs qui peuvent apparaître dans des messages
   ErrorResponse et NoticeResponse. Chaque type de champ a un jeton
   d'identification sur un seul octet. Notez que tout type de champ devrait
   apparaître au moins une fois par message.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">S</code></span></dt><dd><p>
      Sévérité : le contenu du champ est <code class="literal">ERROR</code>,
      <code class="literal">FATAL</code>, ou <code class="literal">PANIC</code> (dans un message
      d'erreur), ou <code class="literal">WARNING</code>, <code class="literal">NOTICE</code>,
      <code class="literal">DEBUG</code>, <code class="literal">INFO</code> ou
      <code class="literal">LOG</code> (dans un message de notification), ou une
      traduction localisée d'un de ces messages. Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">V</code></span></dt><dd><p>
      Sévérité : le contenu du champ est <code class="literal">ERROR</code>,
      <code class="literal">FATAL</code>, ou <code class="literal">PANIC</code> (dans un message
      d'erreur), ou <code class="literal">WARNING</code>, <code class="literal">NOTICE</code>,
      <code class="literal">DEBUG</code>, <code class="literal">INFO</code>, ou
      <code class="literal">LOG</code> (dans un message de notification). Ceci est
      identique au champ <code class="literal">S</code> sauf que son contenu n'est jamais
      localisé. Il est présent uniquement dans les messages générés par un
      serveur <span class="productname">PostgreSQL</span> en version 9.6 ou
      ultérieure.
     </p></dd><dt><span class="term"><code class="literal">C</code></span></dt><dd><p>
      Code : le code SQLSTATE pour l'erreur (voir <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>). Non localisable. Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">M</code></span></dt><dd><p>
      Message : le message d'erreur principal, lisible par un humain. Il
      doit être précis mais court (typiquement une ligne). Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">D</code></span></dt><dd><p>
      Détail : un message d'erreur secondaire et optionnel apportant plus
      d'informations sur le problème. Pourrait utiliser plusieurs lignes.
     </p></dd><dt><span class="term"><code class="literal">H</code></span></dt><dd><p>
      Astuce : une suggestion optionnelle pour corriger le problème.  Ceci
      doit différer du Détail parce qu'il offre un conseil (potentiellement
      inapproprié) plutôt que des faits certains. Pourrait utiliser plusieurs
      lignes.
     </p></dd><dt><span class="term"><code class="literal">P</code></span></dt><dd><p>
      Position : la valeur du champ est un entier décimal ASCII, indiquant
      la position du curseur sur l'erreur comme un index sur la chaîne requête
      originale. Le premier caractère est à l'index 1, et les positions sont
      mesurées en caractères, et non pas en octets.
     </p></dd><dt><span class="term"><code class="literal">p</code></span></dt><dd><p>
      Position interne : ceci est défini de la même façon que le champ
      <code class="literal">P</code>, mais est utilisé quand la position du curseur fait
      référence à une commande générée en interne plutôt qu'une commande
      exécutée par le client. Le champ <code class="literal">q</code> apparaîtra toujours
      quand ce champ apparaît.
     </p></dd><dt><span class="term"><code class="literal">q</code></span></dt><dd><p>
      Requête interne : le texte d'une commande générée en interne. Cela
      pourrait être une requête SQL exécutée par une fonction PL/pgSQL par
      exemple.
     </p></dd><dt><span class="term"><code class="literal">W</code></span></dt><dd><p>
      Où : une indication du contexte dans lequel l'erreur s'est produite.
      Actuellement, cela inclut la pile d'appels des fonctions en langage
      procédural et les requêtes générées en interne. La trace est composée
      d'une entrée par ligne, la plus récente en premier.
     </p></dd><dt><span class="term"><code class="literal">s</code></span></dt><dd><p>
      Nom du schéma : si l'erreur était associée à un objet particulier
      de la base, le nom du schéma contenant cet objet, s'il existe.
     </p></dd><dt><span class="term"><code class="literal">t</code></span></dt><dd><p>
      Nom de la table : si l'erreur était associée à une table
      particulière, le nom de la table. (Référez-vous au champ du nom de
      schéma pour le nom du schéma de la table.)
     </p></dd><dt><span class="term"><code class="literal">c</code></span></dt><dd><p>
      Nom de la colonne : si l'erreur était associée à une colonne
      particulière de la table, le nom de la colonne. (Référez-vous aux champs
      de nom de schéma et de table pour identifier la table.)
     </p></dd><dt><span class="term"><code class="literal">d</code></span></dt><dd><p>
      Nom du type de données : si l'erreur était associée à un type
      de données particulier, le nom du type de données. (Référez-vous au champ
      du nom de schéma pour le nom du schéma du type de données.)
     </p></dd><dt><span class="term"><code class="literal">n</code></span></dt><dd><p>
      Nom de contrainte : si l'erreur était associée à une contrainte
      particulière, le nom de la contrainte. Référez-vous aux champs listés
      ci-dessus pour la table ou le domaine associé. (Dans ce but, les index
      sont traités comme des contraintes, même si elles n'ont pas été créées
      avec une syntaxe de contrainte.)
     </p></dd><dt><span class="term"><code class="literal">F</code></span></dt><dd><p>
      Fichier : le nom du fichier source où l'erreur a été rapportée.
     </p></dd><dt><span class="term"><code class="literal">L</code></span></dt><dd><p>
      Ligne : le numéro de ligne dans le fichier source où l'erreur a été
      rapportée.
     </p></dd><dt><span class="term"><code class="literal">R</code></span></dt><dd><p>
      Routine : le nom de la routine ayant rapporté l'erreur.
     </p></dd></dl></div><div class="note"><h3 class="title">Note</h3><p>
    Les champs du nom du schéma, de la table, de la colonne, du type de données
    et de la contrainte sont fournis seulement pour un nombre limité de types
    d'erreur ; voir <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>. Les clients ne
    doivent pas supposer que la présence d'un de ces champs garantie la présence
    d'un autre champ. Les sources des erreurs observent les relations notées
    ci-dessus, mais les fonctions définies par les utilisateurs pourraient
    utiliser ces champs d'une autre façon. Dans la même veine, les clients ne
    devraient pas supposer que ces champs parlent d'objets actuels dans la base
    actuelle.
   </p></div><p>
   Le client est responsable du formatage des informations affichées ;
   en particulier, il doit diviser les lignes longues si nécessaires. Les
   caractères de retour chariot apparaissant dans les champs du message d'erreur
   doivent être traités comme des changements de paragraphes, pas comme des
   changements de lignes.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="protocol-message-formats.html" title="55.7. Formats de message"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 55.7. Formats de message</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/protocol-error-fields.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="protocol-logicalrep-message-formats.html" title="55.9. Formats des messages de la réplication logique">55.9. Formats des messages de la réplication logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/protocol-error-fields.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/protocol.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
