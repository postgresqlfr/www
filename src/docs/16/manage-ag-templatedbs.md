---
title: "23.3. Bases de données modèles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Bases de données modèles</span><div class="supported-versions">Supported Versions: <a href="../18/manage-ag-templatedbs.html">18</a> / <a href="../17/manage-ag-templatedbs.html">17</a> / <strong>16</strong> / <a href="../15/manage-ag-templatedbs.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="manage-ag-createdb.html" title="23.2. Création d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.2. Création d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/manage-ag-templatedbs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="manage-ag-config.html" title="23.4. Configuration d&#x27;une base de données">23.4. Configuration d&#x27;une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 23\.3\. Bases de données modèles { id="MANAGE-AG-TEMPLATEDBS" }

<div class="pgContent"><p>
   En fait, <code class="command">CREATE DATABASE</code> fonctionne en copiant une base
   de données préexistante. Par défaut, cette commande copie la base de
   données système standard
   <code class="literal">template1</code>.<a id="id-1.6.10.6.2.3" class="indexterm"></a>
   Ainsi, cette base de données est le <span class="quote">« <span class="quote">modèle</span> »</span> à partir duquel
   de nouvelles bases de données sont créées. Si vous ajoutez des objets à
   <code class="literal">template1</code>, ces objets seront copiés dans les bases de
   données utilisateur créées ultérieurement. Ce comportement permet
   d'apporter des modifications locales au jeu standard d'objets des bases de
   données. Par exemple, si vous installez le langage de procédures
   <span class="application">PL/Perl</span> dans <code class="literal">template1</code>,
   celui-ci sera automatiquement disponible dans les bases de données
   utilisateur sans qu'il soit nécessaire de faire quelque chose de spécial au
   moment où ces bases de données sont créées.
  </p><p>
   Néanmoins, <code class="command">CREATE DATABASE</code> ne copie pas les droits
   <code class="command">GRANT</code> au niveau base de données, attachés à la base
   source. La nouvelle base de données a les droits par défaut au niveau base.
  </p><p>
   Il y a une seconde base de données système standard appelée
   <code class="literal">template0</code>.<a id="id-1.6.10.6.4.2" class="indexterm"></a>
   Cette base de données contient les mêmes données que le contenu initial de
   <code class="literal">template1</code>, c'est-à-dire seulement les objets standards
   prédéfinis dans votre version de <span class="productname">PostgreSQL</span>.
   <code class="literal">template0</code> ne devrait jamais être modifiée après que le
   cluster des bases de données ait été créé. En indiquant à <code class="command">CREATE
   DATABASE</code> de copier <code class="literal">template0</code> au lieu de
   <code class="literal">template1</code>, vous pouvez créer une base de données
   utilisateur <span class="quote">« <span class="quote">vierge</span> »</span> (une base où aucun objet défini par un
   utilisateur n'existe et où les objets systèmes n'ont pas été modifiés) qui
   ne contient aucun des ajouts locaux à <code class="literal">template1</code>. Ceci
   est particulièrement pratique quand on restaure une sauvegarde réalisé avec
   <code class="literal">pg_dump</code> : le script de dump devrait être restauré
   dans une base de données vierge pour être sûr de recréer le contenu correct
   de la base de données sauvegardée, sans survenue de conflits avec des
   objets qui auraient été ajoutés à <code class="literal">template1</code>.
  </p><p>
   Une autre raison habituelle de copier <code class="literal">template0</code> au lieu
   de <code class="literal">template1</code> est que les nouvelles options d'encodage et
   de locale peuvent être indiquées lors de la copie de
   <code class="literal">template0</code>, alors qu'une copie de
   <code class="literal">template1</code> doit utiliser les mêmes options. Ceci est dû au
   fait que <code class="literal">template1</code> pourrait contenir des données
   spécifiques à l'encodage ou à la locale alors que
   <code class="literal">template0</code> n'est pas modifiable.
  </p><p>
   Pour créer une base de données à partir de <code class="literal">template0</code>, on
   écrit :
</p></div>

```sql
CREATE DATABASE nom_base TEMPLATE template0;
```

<div class="pgContent"><p>
   dans l'environnement SQL ou
</p><pre class="programlisting">createdb -T template0 <em class="replaceable"><code>nom_base</code></em></pre><p>
   dans le shell.
  </p><p>
   Il est possible de créer des bases de données modèles supplémentaires et, à
   vrai dire, on peut copier n'importe quelle base de données d'un cluster en
   la désignant comme modèle pour la commande <code class="command">CREATE
   DATABASE</code>. Cependant, il importe de comprendre, que ceci n'est pas
   (encore) à prendre comme une commande <span class="quote">« <span class="quote"><code class="command">COPY
   DATABASE</code></span> »</span> de portée générale. La principale limitation est
   qu'aucune autre session ne peut être connectée à la base source tant
   qu'elle est copiée. <code class="command">CREATE DATABASE</code> échouera si une
   autre connexion existe à son lancement. Lors de l'opération de copie, les
   nouvelles connexions à la base source sont empêchées.
  </p><p>
   Deux drapeaux utiles existent dans
   <code class="literal">pg_database</code><a id="id-1.6.10.6.8.2" class="indexterm"></a>
   pour chaque base de données : les colonnes
   <code class="literal">datistemplate</code> et <code class="literal">datallowconn</code>.
   <code class="literal">datistemplate</code> peut être positionné à vrai pour indiquer
   qu'une base de données a vocation à servir de modèle à <code class="command">CREATE
   DATABASE</code>. Si ce drapeau est positionné à vrai, la base de données
   peut être clonée par tout utilisateur ayant le droit
   <code class="literal">CREATEDB</code> ; s'il est positionné à faux, seuls les
   superutilisateurs et le propriétaire de la base de données peuvent la
   cloner. Si <code class="literal">datallowconn</code> est positionné à faux, alors
   aucune nouvelle connexion à cette base de données n'est autorisée (mais les
   sessions existantes ne sont pas terminées simplement en positionnant ce
   drapeau à faux). La base de données <code class="literal">template0</code> est
   normalement marquée <code class="literal">datallowconn = false</code> pour empêcher
   qu'elle ne soit modifiée. Aussi bien <code class="literal">template0</code> que
   <code class="literal">template1</code> devraient toujours être marquées
   <code class="literal">datistemplate = true</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="literal">template1</code> et <code class="literal">template0</code> n'ont pas de
    statut particulier en dehors du fait que <code class="literal">template1</code> est
    la base de données source par défaut pour la commande <code class="command">CREATE
    DATABASE</code>. Par exemple, on pourrait supprimer
    <code class="literal">template1</code> et la recréer à partir de
    <code class="literal">template0</code> sans effet secondaire gênant. Ce procédé peut
    être utile lorsqu'on a encombré <code class="literal">template1</code> d'objets
    inutiles. (Pour supprimer <code class="literal">template1</code>, cette dernière
    doit avoir le statut <code class="literal">pg_database.datistemplate</code> à
    <code class="literal">false</code>.
   </p><p>
    La base de données <code class="literal">postgres</code> est aussi créé quand le
    groupe est initialisé. Cette base de données a pour but de devenir une
    base de données par défaut pour la connexion des utilisateurs et
    applications. C'est une simple copie de <code class="literal">template1</code> et
    peut être supprimée et re-créée si nécessaire.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="manage-ag-createdb.html" title="23.2. Création d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.2. Création d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/manage-ag-templatedbs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="manage-ag-config.html" title="23.4. Configuration d&#x27;une base de données">23.4. Configuration d&#x27;une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/manage-ag-templatedbs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/manage-ag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
