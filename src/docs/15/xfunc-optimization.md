---
title: "38.11. Informations d'optimisation de fonction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Informations d'optimisation de fonction</span><div class="supported-versions">Supported Versions: <a href="../18/xfunc-optimization.html">18</a> / <a href="../17/xfunc-optimization.html">17</a> / <a href="../16/xfunc-optimization.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="xfunc-c.html" title="38.10. Fonctions en langage C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.10. Fonctions en langage C</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-optimization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xaggr.html" title="38.12. Agrégats utilisateur">38.12. Agrégats utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.11\. Informations d'optimisation de fonction { id="XFUNC-OPTIMIZATION" }

<div class="pgContent"><a id="id-1.8.3.14.2" class="indexterm"></a><p>
     Par défaut, une fonction est juste une <span class="quote">« <span class="quote">boîte noire</span> »</span>
     dont la base de données connait très peu le comportement. De ce fait,
     il peut arriver que les requêtes utilisant la fonction se trouvent
     exécutées beaucoup moins efficacement qu'elles ne pourraient.
     Il est possible de fournir une connaissance supplémentaire qui aide
     le planificateur à optimiser les appels de fonctions.
    </p><p>
     Quelques indications basiques peuvent être données via les annotations
     déclaratives présentes dans la commande <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE FUNCTION</code></a>.
     La plus importante de celles-ci est la <a class="link" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">
      catégorie de volatilité</a> (<code class="literal">IMMUTABLE</code>, <code class="literal">STABLE</code>,
     ou <code class="literal">VOLATILE</code>) ; on doit toujours être très soucieux
     de la spécifier correctement lorsqu'on définit une fonction.
     La propriété de sûreté face au parallélisme (<code class="literal">PARALLEL
      UNSAFE</code>, <code class="literal">PARALLEL RESTRICTED</code>, ou
     <code class="literal">PARALLEL SAFE</code>) doit également être spécifiée
     pour espérer utiliser la fonction dans des requêtes parallélisées.
     Il peut aussi être utile de spécifier le coût estimé de l'exécution
     de la fonction, et le nombre de lignes qu'une fonction
     renvoyant un ensemble d'enregistrements est estimée renvoyer.
     Toutefois, la manière déclarative de spécifier ces deux informations
     ne permet seulement que de donner une valeur constante, ce qui est
     souvent inadéquat.
    </p><p>
     Il est aussi possible de rattacher une <em class="firstterm">fonction
      de support de planification</em> à une fonction appelable
     en SQL (appelée <em class="firstterm">fonction cible</em>), et
     ainsi de fournir sur la fonction cible une connaissance
     qui serait trop complexe à être représentée déclarativement.
     Les fonctions de support de planification doivent être écrites en
     C (alors que leurs fonctions cibles peuvent ne pas l'être), ce qui en
     fait une fonctionnalité avancée que relativement peu de personnes
     utiliseront.
    </p><p>
     Une fonction de support de planification doit avoir la signature SQL
     </p><pre class="programlisting">
supportfn(internal) returns internal
     </pre><p>
     Elle est rattachée à sa fonction cible en spécifiant la clause
     <code class="literal">SUPPORT</code> dans la création de la fonction cible.
    </p><p>
     Les détails de l'API des fonctions de support de planification
     se trouvent dans le fichier
     <code class="filename">src/include/nodes/supportnodes.h</code> dans le code
     source de <span class="productname">PostgreSQL</span>. Ici, on ne fournit
     qu'une vue d'ensemble de ce que les fonctions de support de planification
     peuvent faire.
     L'ensemble des demandes possibles adressables à une fonction de support
     est extensible, si bien que d'autres choses seront possibles dans
     des versions ultérieures.
    </p><p>
     Certains appels de fonctions peuvent être simplifiés lors de la
     planification en se basant sur les propriétés spécifiques de la fonction.
     Par exemple, <code class="literal">int4mul(n, 1)</code> pourrait être simplifié par
     <code class="literal">n</code>. Ce type de transformation peut être exécuté
     par une fonction de support de planification, en lui faisant implémenter
     le type de demande <code class="literal">SupportRequestSimplify</code>.
     La fonction de support va être appelée pour chaque instance de la
     fonction cible trouvée dans l'arbre d'analyse de la requête.
     Si elle trouve qu'un appel particulier peut être simplifié en
     une autre forme, elle est capable de construire et renvoyer
     un arbre d'analyse représentant cette expression. Cela fonctionnera
     automatiquement pour les opérateurs basés sur cette fonction,
     également  --  dans l'exemple juste ci-dessus, <code class="literal">n * 1</code>
     serait aussi simplifié en <code class="literal">n</code>.
     (Mais notez que c'est juste un exemple ; cette optimisation particulière
     n'est pas réellement mise en œuvre par <span class="productname">PostgreSQL</span>.)
     Nous ne garantissons pas que <span class="productname">PostgreSQL</span> n'appelera
     jamais la fonction cible dans les cas que la fonction de support pourrait
     simplifier. Assurez-vous d'une équivalence rigoureuse entre l'expression
     simplifiée et l'exécution réelle de la fonction cible.
    </p><p>
     Pour les fonctions cible qui renvoient un booléen, il est souvent utile
     d'estimer la fraction des lignes qui vont être sélectionnées par une clause
     <code class="literal">WHERE</code> utilisant cette fonction. Ceci est réalisable avec
     une fonction de support qui implémente le type de demande
     <code class="literal">SupportRequestSelectivity</code>.
    </p><p>
     Si le temps d'exécution d'une fonction cible est très dépendant
     de ses entrées, il peut être utile de fournir un coût d'exécution
     non constant pour celle-ci.
     Ceci est réalisable avec une fonction de support implémentant
     le type de demande <code class="literal">SupportRequestCost</code>.
    </p><p>
     Pour les fonctions cibles qui renvoient des ensembles de lignes,
     il est souvent utile de fournir une estimation non constante du
     nombre de lignes renvoyées.
     Ceci est réalisable avec une fonction de support implémentant
     le type de demande <code class="literal">SupportRequestRows</code>.
    </p><p>
     Pour les fonctions cibles qui renvoient un booléen, il est envisageable
     de convertir un appel de fonction au niveau d'un <code class="literal">WHERE</code> vers une ou
     plusieurs clauses d'un opérateur indexable. Ces clauses peuvent être
     exactement équivalentes à la condition de la fonction, ou bien elles peuvent
     être plus faibles (c'est-à-dire qu'elles peuvent accepter certaines
     valeurs que la condition via la fonction n'accepte pas).
     Dans ce dernier cas, la condition d'index est dite
     <em class="firstterm">avec perte</em>; elle peut toujours être utilisée
     pour un parcours d'index, mais la fonction devra être appelée pour chaque
     ligne renvoyée par l'index pour vérifier qu'elle satisfait la condition
     <code class="literal">WHERE</code>.
     Pour créer de telles conditions, la fonction de support doit implémenter
     le type de demande <code class="literal">SupportRequestIndexCondition</code>.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xfunc-c.html" title="38.10. Fonctions en langage C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.10. Fonctions en langage C</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-optimization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xaggr.html" title="38.12. Agrégats utilisateur">38.12. Agrégats utilisateur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/xfunc-optimization.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xfunc.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
