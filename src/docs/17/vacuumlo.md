---
title: "vacuumlo"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib-prog.html">Programmes supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="contrib-prog-client.html">Applications clients</a></span> » <span class="breadcrumb-node"><span class="application">vacuumlo</span></span><div class="supported-versions">Supported Versions: <a href="../18/vacuumlo.html">18</a> / <strong>17</strong> / <a href="../16/vacuumlo.html">16</a> / <a href="../15/vacuumlo.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="oid2name.html" title="oid2name"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> oid2name</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib-prog-client.html" title="G.1. Applications clients"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/vacuumlo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-prog-server.html" title="G.2. Applications serveurs">G.2. Applications serveurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="VACUUMLO"></a><div class="titlepage"></div><a id="id-1.11.8.4.4.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">vacuumlo</span></span>

<div class="pgContent"><p>vacuumlo — supprimer les Large Objects orphelins à partir d'une base de
   données <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.11.8.4.4.4.1"><code class="command">vacuumlo</code> [<em class="replaceable"><code>option</code></em>...]  <em class="replaceable"><code>nom_base</code></em>... </p></div></div>

## Description { id="id-1.11.8.4.4.5" }

<div class="pgContent"><p>
   <span class="application">vacuumlo</span> est un outil simple qui supprimera tous
   les « Large Objects » <span class="quote">« <span class="quote">orphelins</span> »</span> d'une base de
   données <span class="productname">PostgreSQL</span>. Un « Large
   Object » orphelin est tout « Large Object » dont l'OID
   n'apparaît dans aucune colonne <code class="type">oid</code> ou <code class="type">lo</code> de la
   base de données.
  </p><p>
   Si vous l'utilisez, vous pourriez être intéressé par le trigger
   <code class="function">lo_manage</code> du module <a class="xref" href="lo.html" title="F.21. lo -- gérer les Large Objects">lo</a>.
   <code class="function">lo_manage</code> est utile pour tenter d'éviter la création
   de « Large Object » orphelins.
  </p><p>
   Toutes les bases de données indiquées sur la ligne de commande sont
   traitées.
  </p></div>

## Options { id="id-1.11.8.4.4.6" }

<div class="pgContent"><p>
   <span class="application">vacuumlo</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-l <em class="replaceable"><code>limite</code></em></code><br /></span><span class="term"><code class="option">--limit=<em class="replaceable"><code>limite</code></em></code></span></dt><dd><p>
       Ne supprime pas plus de <em class="replaceable"><code>limite</code></em> Large Objects par
       transactions (par défaut 1000). Comme le serveur acquiert un verrou par
       Large Object à supprimer, supprimer beaucoup de Large Objects en une seule
       transaction risque de dépasser la limite imposée par le paramètre
       <a class="xref" href="runtime-config-locks.html#GUC-MAX-LOCKS-PER-TRANSACTION">max_locks_per_transaction</a>. Configurez la limite à
       zéro si vous voulez tout supprimer en une seule transaction.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>Ne supprime rien, affiche simplement ce qu'il aurait fait.</p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>Écrit de nombreux messages de progression.</p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">vacuumlo</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">vacuumlo</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">vacuumlo</span> accepte aussi les arguments en ligne de
   commande pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>nom_hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>nom_hôte</code></em></code></span></dt><dd><p>Hôte du serveur de la base.</p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>Port du serveur.</p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>Nom d'utilisateur pour la connexion.</p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une autre
       façon (par exemple avec le fichier <code class="filename">.pgpass</code>), la
       tentative de connexion échouera. Cette option peut être utile pour les
       scripts où aucun utilisateur n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">vacuumlo</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">vacuumlo</span> demandera automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">vacuumlo</span> perdra une tentative de
       connexion pour trouver que le serveur veut un mot de passe. Dans certains
       cas, il est préférable d'ajouter l'option <code class="option">-W</code> pour éviter
       la tentative de connexion.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.11.8.4.4.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd></dl></div><p>
   Cet utilitaire, comme la plupart des autres utilitaires
   <span class="productname">PostgreSQL</span>, utilise également les
   variables d'environnement supportées par
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut, ou
   non, utiliser de la couleur dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div>

## Notes { id="id-1.11.8.4.4.8" }

<div class="pgContent"><p>
   <span class="application">vacuumlo</span> fonctionne avec la méthode suivante.
   Tout d'abord, <span class="application">vacuumlo</span> construit une table
   temporaire contenant tous les OID des Large Objects se trouvant dans la base
   sélectionnée. Puis, il parcourt toutes les colonnes de la base qui sont du
   type <code class="type">oid</code> ou <code class="type">lo</code>, et supprime toutes les entrées
   correspondantes de la table temporaire. (Note : seuls sont pris en compte
   les types de ces noms ; en particulier, les domaines utilisant ces
   types ne sont pas pris en compte.)  Les enregistrements restants dans la
   table temporaire sont identifiés comme les Large Objects orphelins. Ils sont
   supprimés.
  </p></div>

## Auteur { id="id-1.11.8.4.4.9" }

<div class="pgContent"><p>
   Peter Mount <code class="email">&lt;<a class="email" href="mailto:peter@retep.org.uk">peter@retep.org.uk</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="oid2name.html" title="oid2name"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> oid2name</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib-prog-client.html" title="G.1. Applications clients"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/vacuumlo.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-prog-server.html" title="G.2. Applications serveurs">G.2. Applications serveurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/vacuumlo.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/vacuumlo.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
