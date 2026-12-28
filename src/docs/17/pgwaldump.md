---
title: "pg_waldump"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_waldump</span></span><div class="supported-versions">Supported Versions: <a href="../18/pgwaldump.html">18</a> / <strong>17</strong> / <a href="../16/pgwaldump.html">16</a> / <a href="../15/pgwaldump.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgupgrade.html" title="pg_upgrade"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_upgrade</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgwaldump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgwalsummary.html" title="pg_walsummary">pg_walsummary <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="PGWALDUMP"></a><div class="titlepage"></div><a id="id-1.9.5.14.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_waldump</span></span>

<div class="pgContent"><p>pg_waldump — affiche une version lisible du contenu des fichiers WAL
   (journaux de transactions) d'une instance
   <span class="productname">PostgreSQL</span>
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.14.4.1"><code class="command">pg_waldump</code> [<code class="option">option</code>...] [<code class="option">startseg</code> [<code class="option">endseg</code>]]</p></div></div>

## Description { id="R1-APP-PGWALDUMP-1" }

<div class="pgContent"><p>
   <code class="command">pg_waldump</code> affiche une version lisible des journaux de
   transactions (appelés aussi fichiers WAL), ce qui peut être très utile pour
   le debugging ou l'apprentissage.
  </p><p>
   Cet utilitaire peut seulement être lancé par l'utilisateur qui a installé
   l'instance car il nécessite un accès en lecture seule sur le répertoire
   principal des données.
  </p></div>

## Options { id="id-1.9.5.14.6" }

<div class="pgContent"><p>
   Les options suivantes de la ligne de commande vérifient l'emplacement et
   le format de la sortie :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>startseg</code></em></span></dt><dd><p>
       On commence à lire au niveau du segment de journal spécifié.
       Implicitement, cela détermine le chemin dans lequel les fichiers vont
       être cherchés et la timeline à utiliser.
      </p></dd><dt><span class="term"><em class="replaceable"><code>endseg</code></em></span></dt><dd><p>
       On arrête de lire au niveau du segment de journal spécifié.
      </p></dd><dt><span class="term"><code class="option">-b</code><br /></span><span class="term"><code class="option">--bkp-details</code></span></dt><dd><p>
       Permet de renvoyer des informations détaillées sur les blocs de
       sauvegarde.
      </p></dd><dt><span class="term"><code class="option">-B <em class="replaceable"><code>block</code></em></code><br /></span><span class="term"><code class="option">--block=<em class="replaceable"><code>block</code></em></code></span></dt><dd><p>
       Affiche seulement les enregistrements qui modifient le bloc indiqué.  La
       relation doit aussi être indiquée avec les arguments
       <code class="option">--relation</code> ou <code class="option">-R</code>.
      </p></dd><dt><span class="term"><code class="option">-e <em class="replaceable"><code>end</code></em></code><br /></span><span class="term"><code class="option">--end=<em class="replaceable"><code>end</code></em></code></span></dt><dd><p>
       Arrête la lecture à une position dans le journal spécifié, au lieu de
       lire jusqu'à la fin du flux.
      </p></dd><dt><span class="term"><code class="option">-f</code><br /></span><span class="term"><code class="option">--follow</code></span></dt><dd><p>
       Après avoir atteint la fin d'un fichier WAL valide, la commande
       vérifie toutes les secondes si un nouveau fichier WAL est apparu.
      </p></dd><dt><span class="term"><code class="option">-F <em class="replaceable"><code>fork</code></em></code><br /></span><span class="term"><code class="option">--fork=<em class="replaceable"><code>fork</code></em></code></span></dt><dd><p>
       Affiche seulement les enregistrements qui modifient des blocs
       dans le <span class="foreignphrase"><em class="foreignphrase">fork</em></span> donné.  Les valeurs valides
       sont <code class="literal">main</code> pour la partie principale,
       <code class="literal">fsm</code> pour la carte des espaces libres,
       <code class="literal">vm</code> pour la carte de visibilité, et
       <code class="literal">init</code> pour la partie init.
      </p></dd><dt><span class="term"><code class="option">-n <em class="replaceable"><code>limite</code></em></code><br /></span><span class="term"><code class="option">--limit=<em class="replaceable"><code>limite</code></em></code></span></dt><dd><p>
       Affiche seulement le nombre spécifié d'enregistrements, puis s'arrête.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>chemin</code></em></code><br /></span><span class="term"><code class="option">--path=<em class="replaceable"><code>chemin</code></em></code></span></dt><dd><p>
       Indique un répertoire où rechercher les segments de journaux de
       transactions ou un répertoire contenant un sous-répertoire
       <code class="literal">pg_wal</code> qui contient ces fichiers. Par défaut,
       l'outil recherche dans le répertoire courant, dans le sous-répertoire
       <code class="literal">pg_wal</code> du répertoire courant et dans le
       sous-répertoire <code class="literal">pg_wal</code> du répertoire ciblé par
       <code class="envar">PGDATA</code>.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       N'affiche aucun message, sauf en cas d'erreurs. Cette option peut être
       utile quand vous voulez connaître l'intervalle d'enregistrements
       pouvant être analysés mais que vous n'ayez pas besoin du contenu des
       enregistrements.
      </p></dd><dt><span class="term"><code class="option">-r <em class="replaceable"><code>rmgr</code></em></code><br /></span><span class="term"><code class="option">--rmgr=<em class="replaceable"><code>rmgr</code></em></code></span></dt><dd><p>
       N'affiche que les enregistrements générés par le gestionnaire de
       ressources spécifié.  Vous pouvez indiquer l'option plusieurs fois pour
       sélectionner plusieurs gestionnaires de ressources.  Si
       <code class="literal">list</code> est positionné comme un nom, alors cela affiche
       la liste des gestionnaires valides, puis quitte.  </p><p> Les
       extensions peuvent définir des gestionnaires personnalisés de ressources,
       mais <span class="application">pg_waldump</span> ne charge pas le module d'extension
       et de ce fait, ne
       reconnaît pas les gestionnaires personnalisés de ressources par nom. À la
       place, vous pouvez indiquer les gestionnaires personnalisés de ressource
       comme <code class="literal">custom###</code> où <code class="literal">###</code> est
       l'identifiant du gestionnaire de ressources sur trois chiffres. Les noms
       de cette forme seront toujours considérés valides.
      </p></dd><dt><span class="term"><code class="option">-R <em class="replaceable"><code>tblspc</code></em>/<em class="replaceable"><code>db</code></em>/<em class="replaceable"><code>rel</code></em></code><br /></span><span class="term"><code class="option">--relation=<em class="replaceable"><code>tblspc</code></em>/<em class="replaceable"><code>db</code></em>/<em class="replaceable"><code>rel</code></em></code></span></dt><dd><p>
       Affiche seulement les enregistrements qui modifient des blocs dans la
       relation indiquée. La relation est indiquée avec l'OID du tablespace,
       l'OID de la base et le relfilenode, séparés par des slashs, par exemple
       <code class="literal">1234/12345/12345</code>. C'est le même format utilisé pour
       les relations dans la sortie du programme.
      </p></dd><dt><span class="term"><code class="option">-s <em class="replaceable"><code>début</code></em></code><br /></span><span class="term"><code class="option">--start=<em class="replaceable"><code>début</code></em></code></span></dt><dd><p>
       Position dans le journal de début de lecture. Par défaut, la lecture
       commence au premier enregistrement valide trouvé dans le fichier le
       plus ancien trouvé.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>timeline</code></em></code><br /></span><span class="term"><code class="option">--timeline=<em class="replaceable"><code>timeline</code></em></code></span></dt><dd><p>
       La timeline des journaux depuis laquelle on lit les enregistrements.
       Le comportement par défaut prendra la valeur trouvée dans
       <em class="replaceable"><code>startseg</code></em>, s'il est spécifié, sinon la
       valeur par défaut sera 1. La valeur peut être spécifiée en décimal ou
       hexadécimal, par exemple <code class="literal">17</code> or <code class="literal">0x11</code>.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_waldump</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--fullpage</code></span></dt><dd><p>
       Affiche seulement les enregistrements qui incluent des images de bloc
       complet.
      </p></dd><dt><span class="term"><code class="option">-x <em class="replaceable"><code>xid</code></em></code><br /></span><span class="term"><code class="option">--xid=<em class="replaceable"><code>xid</code></em></code></span></dt><dd><p>
       N'affiche que les enregistrements marqués avec l'identifiant de
       transaction donné.
      </p></dd><dt><span class="term"><code class="option">-z</code><br /></span><span class="term"><code class="option">--stats[=enregistrement]</code></span></dt><dd><p>
       Affiche un résumé des statistiques (nombre, taille des enregistrements
       et bloc complet) au lieu des enregistrements individuels. En option,
       il peut générer les statistiques par enregistrement plutôt que par
       gestionnaire de ressources.
      </p><p>
       Si <span class="application">pg_waldump</span> est terminé par le signal
       <span class="systemitem">SIGINT</span> (<span class="keycap"><strong>Control</strong></span>+<span class="keycap"><strong>C</strong></span>), le
       résumé des statistiques calculées est affiché jusqu'à ce moment. Cette
       opération n'est pas supportée sur <span class="productname">Windows</span>.
      </p></dd><dt><span class="term"><code class="option">--save-fullpage=<em class="replaceable"><code>save_path</code></em></code></span></dt><dd><p>
       Sauvegarde des images complètes de blocs trouvées dans les
       enregistrements des journaux de transaction. Les images sont stockées
       dans le répertoire <em class="replaceable"><code>save_path</code></em>. Elles sont
       sujettes aux mêmes critères de filtre et de limitation que les
       enregistrements affichés.
      </p><p>
       Les images complètes de bloc sont sauvegardées avec le format de nom de
       fichier suivant :
       <code class="literal"><em class="replaceable"><code>TIMELINE</code></em>-<em class="replaceable"><code>LSN</code></em>.<em class="replaceable"><code>RELTABLESPACE</code></em>.<em class="replaceable"><code>DATOID</code></em>.<em class="replaceable"><code>RELNODE</code></em>.<em class="replaceable"><code>BLKNO</code></em>_<em class="replaceable"><code>FORK</code></em></code>

        Les noms de fichiers sont composés des parties suivantes :
        </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Composant</th><th>Description</th></tr></thead><tbody><tr><td>TIMELINE</td><td>La timeline du fichier segment où l'enregistrement
            est situé, formatée sous la forme d'un nombre hexadécimal sur 8
            caractères <code class="literal">%08X</code></td></tr><tr><td>LSN</td><td>Le <acronym class="acronym">LSN</acronym> de l'enregistrement pour cette
            image, formaté sous la forme d'un nombre hexadécimal sur 8
            caractères <code class="literal">%08X-%08X</code></td></tr><tr><td>RELTABLESPACE</td><td>OID du tablespace du bloc</td></tr><tr><td>DATOID</td><td>OID de la base du bloc</td></tr><tr><td>RELNODE</td><td>numéro de fichier du bloc</td></tr><tr><td>BLKNO</td><td>numéro de bloc</td></tr><tr><td>FORK</td><td>
             Le nom du fork d'où provient l'image complète de bloc, par exemple
             <code class="literal">main</code>, <code class="literal">fsm</code>,
             <code class="literal">vm</code> ou <code class="literal">init</code>.
            </td></tr></tbody></table></div><p>
       </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_waldump</span> puis quitte.
      </p></dd></dl></div><p>
  </p></div>

## Environment { id="id-1.9.5.14.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Répertoire des données ; voir aussi l'option <code class="option">-p</code>.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.5.14.8" }

<div class="pgContent"><p>
   Les résultats peuvent être erronés lorsque le serveur est démarré.
  </p><p>
   Seule la timeline spécifiée est affichée (ou celle par défaut s'il n'y en a
   pas de spécifiée). Les enregistrements des autres timelines sont ignorés.
  </p><p>
   <span class="application">pg_waldump</span> ne peut pas lire les fichiers
   suffixés avec <code class="literal">.partial</code>. Si ces fichiers ont tout de même
   besoin d'être lus, le suffixe <code class="literal">.partial</code> doit être retiré
   du nom du fichier.
  </p></div>

## Voir aussi { id="id-1.9.5.14.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="wal-internals.html" title="28.6. Vue interne des journaux de transaction">Section 28.6</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgupgrade.html" title="pg_upgrade"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_upgrade</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgwaldump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgwalsummary.html" title="pg_walsummary">pg_walsummary <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pgwaldump.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_waldump.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
