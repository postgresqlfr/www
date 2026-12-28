---
title: "Chapitre 58. Écrire un gestionnaire de langage procédural"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Écrire un gestionnaire de langage procédural</span><div class="supported-versions">Supported Versions: <a href="../18/plhandler.html">18</a> / <a href="../17/plhandler.html">17</a> / <a href="../16/plhandler.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="nls-programmer.html" title="57.2. Pour le développeur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.2. Pour le développeur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plhandler.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Chapitre 59. Écrire un wrapper de données distantes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 58\. Écrire un gestionnaire de langage procédural { id="PLHANDLER" }

<div class="pgContent"><a id="id-1.10.9.2" class="indexterm"></a><p>
  Tous les appels de fonctions écrites dans un langage autre que celui
  de l'interface <span class="quote">« <span class="quote">version 1</span> »</span> pour les langages compilés (ce qui
  inclut les fonctions dans les langages procéduraux utilisateur, les
  fonctions SQL), passent par une fonction spécifique au langage du
  <em class="firstterm">gestionnaire d'appels</em>.
  Le gestionnaire d'appels exécute la fonction de manière appropriée,
  par exemple en interprétant le code source fourni. Ce chapitre
  décrit l'écriture du gestionnaire d'appels d'un nouveau langage
  procédural.
 </p><p>
  Le gestionnaire d'appel d'un langage procédural est une fonction
  <span class="quote">« <span class="quote">normale</span> »</span> qui doit être écrite dans un langage compilé tel que
  le C, en utilisant l'interface version-1, et enregistrée sous
  <span class="productname">PostgreSQL</span> comme une fonction sans argument
  et retournant le type <code class="type">language_handler</code>. Ce pseudo-type spécial
  identifie la fonction comme gestionnaire d'appel et empêche son appel
  à partir des commandes SQL.
  Pour plus de détails sur les conventions d'appels et le chargement
  dynamique en langage C, voir <a class="xref" href="xfunc-c.html" title="38.10. Fonctions en langage C">Section 38.10</a>.
 </p><p>
  L'appel du gestionnaire d'appels est identique à celui de toute
  autre fonction : il reçoit un pointeur de <code class="type">structure</code>
  <code class="structname">FunctionCallInfoBaseData</code> qui contient les
  valeurs des arguments et d'autres informations de la fonction appelée.
  Il retourne un résultat <code class="type">Datum</code> (et, initialise
  le champ <code class="structfield">isnull</code> de la structure
  <code class="structname">FunctionCallInfoBaseData</code> si un résultat SQL NULL doit
  être retourné). La différence entre un gestionnaire d'appels et une
  fonction ordinaire se situe au niveau du champ
  <code class="structfield">flinfo-&gt;fn_oid</code> de la structure
  <code class="structname">FunctionCallInfoBaseData</code>. Dans le cas du gestionnaire
  d'appels, il contiendra l'OID de la fonction à appeler, et non pas celui du
  gestionnaire d'appels lui-même.
  Le gestionnaire d'appels utilise ce champ pour déterminer la
  fonction à exécuter. De plus, la liste d'arguments passée a été dressée
  à partir de la déclaration de la fonction cible, et non pas en
  fonction du gestionnaire d'appels.
 </p><p>
  C'est le gestionnaire d'appels qui récupère l'entrée de la
  fonction dans la table système <code class="classname">pg_proc</code> et
  analyse les types des arguments et de la valeur de retour de la fonction
  appelée. La clause <code class="literal">AS</code> de la commande
  <code class="command">CREATE FUNCTION</code> se situe dans la
  colonne <code class="literal">prosrc</code> de
  <code class="classname">pg_proc</code>. Il s'agit généralement du texte source du
  langage procédural lui-même (comme pour PL/Tcl) mais, en théorie, cela
  peut être un chemin vers un fichier ou tout ce qui indique
  au gestionnaire d'appels les détails des actions à effectuer.
 </p><p>
  Souvent, la même fonction est appelée plusieurs fois dans la même
  instruction SQL.
  L'utilisation du champ <code class="structfield">flinfo-&gt;fn_extra</code>
  évite au gestionnaire d'appels de répéter la recherche des informations
  concernant la fonction appelée. Ce champ, initialement
  <code class="symbol">NULL</code>, peut être configuré par le gestionnaire d'appels pour
  pointer sur l'information concernant la fonction appelée. Lors des appels
  suivants, si <code class="structfield">flinfo-&gt;fn_extra</code> est différent
  de <code class="symbol">NULL</code>, alors il peut être utilisé et l'étape de
  recherche d'information évitée. Le gestionnaire d'appels doit
  s'assurer que <code class="structfield">flinfo-&gt;fn_extra</code> pointe sur une
  zone mémoire qui restera allouée au moins jusqu'à la fin de la requête en
  cours, car une structure de données <code class="structname">FmgrInfo</code> peut
  être conservée aussi longtemps. Cela peut être obtenu par l'allocation
  des données supplémentaires dans le contexte mémoire spécifié par
  <code class="structfield">flinfo-&gt;fn_mcxt</code> ; de telles données
  ont la même espérance de vie que <code class="structname">FmgrInfo</code>.
  Le gestionnaire peut également choisir d'utiliser un contexte mémoire de
  plus longue espérance de vie de façon à
  mettre en cache sur plusieurs
  requêtes les informations concernant les définitions des fonctions.
 </p><p>
  Lorsqu'une fonction en langage procédural est appelée via un trigger,
  aucun argument ne lui est passé de façon traditionnelle mais le champ
  <code class="structfield">context</code> de
  <code class="structname">FunctionCallInfoBaseData</code> pointe sur une structure
  <code class="structname">TriggerData</code>. Il n'est pas
  <code class="symbol">NULL</code> comme c'est le cas dans les appels de fonctions standard.
  Un gestionnaire de langage doit fournir les mécanismes pour que les
  fonctions de langages procéduraux obtiennent les informations du
  trigger.
 </p><p>
  Un modèle de gestionnaire de langage procédural écrit sous la forme d'une
  extension C est fourni dans <code class="literal">src/test/modules/plsample</code>.
  C'est un exemple fonctionnel démontrant une façon de créer un tel
  gestionnaire, de traiter des paramètres et de renvoyer une valeur. Il
  suffit de remplacer les points de suspension par quelques milliers de
  lignes de code pour compléter ce modèle.
 </p><p>
  Lorsque la fonction du gestionnaire est compilée dans un module chargeable
  (voir <a class="xref" href="xfunc-c.html#DFUNC" title="38.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 38.10.5</a>), les commandes suivantes enregistrent le langage
  procédural défini dans l'exemple :
  </p></div>

```sql
CREATE FUNCTION plsample_call_handler() RETURNS language_handler
    AS 'nomfichier'
    LANGUAGE C;
CREATE LANGUAGE plsample
    HANDLER plsample_call_handler;
  
```

<div class="pgContent"><p>
 </p><p>
  Bien que fournir un gestionnaire d'appels est suffisant pour créer un
  langage de procédures minimal, il existe deux autres fonctions qui peuvent
  être fournies pour faciliter l'utilisation du langage. Ce sont les
  fonctions de validation (<em class="firstterm">validator</em>) et de
  traitement en ligne (<em class="firstterm">inline handler</em>). Une fonction
  de validation peut être fournie pour activer une vérification spécifique
  au langage lors du <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>. Une fonction de
  traitement en ligne sera utilisé pour supporter les blocs de code anonymes
  exécutés via la commande <a class="xref" href="sql-do.html" title="DO"><span class="refentrytitle">DO</span></a>.
 </p><p>
  Si une fonction de validation est fournie par un langage de procédures,
  elle doit être déclarée comme une fonction prenant un seul paramètre, de
  type <code class="type">oid</code>. Le résultat de la validation est ignoré, donc elle
  peut renvoyer le type <code class="type">void</code>. La fonction de validation sera
  appelée à la fin de la commande <code class="command">CREATE FUNCTION</code> qui a
  créé ou mis à jour une fonction écrite dans ce langage. L'OID passé en
  argument est l'OID de la fonction, disponible dans le catalogue
  <code class="classname">pg_proc</code>. La fonction de validation doit récupérer
  cette ligne de la façon habituelle et réaliser les vérifications
  appropriées. Tout d'abord, elle appelle
  <code class="function">CheckFunctionValidatorAccess()</code> pour diagnostiquer les
  appels explicites au validateur que l'utilisateur ne peut pas réaliser
  via <code class="command">CREATE FUNCTION</code>.
  Les vérifications typiques incluent la vérification du
  support des types en arguments et en sortie, ainsi que la vérification
  syntaxique du corps de la requête pour ce langage. Si la fonction de
  validation est satisfait par la fonction, elle quitte sans erreur. Si, par
  contre, elle trouve une erreur, elle doit rapporter cette erreur au travers
  du mécanisme <code class="function">ereport()</code> standard. Renvoyer une erreur
  forcera une annulation de la transaction et empêchera du même coup
  l'enregistrement de la fonction dont la définition est erronée.
 </p><p>
  Les fonctions de validation devraient typiquement accepter le paramètre
  <a class="xref" href="runtime-config-client.html#GUC-CHECK-FUNCTION-BODIES">check_function_bodies</a> : s'il est désactivé,
  alors toute vérification coûteuse ou spécifique au contexte devrait être
  abandonnée. Si le langage permet l'exécution de code à la compilation,
  le validateur doit supprimer les vérifications qui impliquerait une
  telle exécution. En particulier, ce paramètre est désactivé par
  <span class="application">pg_dump</span>, pour qu'il puisse charger le langage
  de procédures sans avoir à s'inquiéter des effets de bord et des dépendances
  possibles dans le
  corps des procédures stockées avec d'autres objets de la base de données.
  (À cause de cela, le gestionnaire d'appels doit éviter de supposer que la
  fonction de validation a vérifié complètement la fonction. Le but d'avoir
  une fonction de validation n'est pas d'éviter au gestionnaire d'appels de
  faire des vérifications, mais plutôt de notifier immédiatement à
  l'utilisateur si des erreurs évidentes apparaissent dans la commande
  <code class="command">CREATE FUNCTION</code>.)
  Bien que le choix de ce qui est à vérifier est laissé à la discrétion de la
  fonction de validation, il faut noter que le code de <code class="command">CREATE
   FUNCTION</code> exécute seulement les clauses <code class="literal">SET</code>
  attachées à la fonction quand le paramètre
  <code class="varname">check_function_bodies</code> est activé. Du coup, les vérifications
  dont les résultats pourraient être affectés par les paramètres en question
  doivent être ignorées quand <code class="varname">check_function_bodies</code> est
  désactivé pour éviter des échecs erronés lors du chargement d'une sauvegarde.
 </p><p>
  Si une fonction de traitement en ligne est fournie au langage de
  procédures, elle doit être déclarée comme une fonction acceptant un seul
  paramètre de type <code class="type">internal</code>. Le résultat de la fonction de
  traitement en ligne est ignoré, donc elle peut renvoyer le type
  <code class="type">void</code>. Elle sera appelée quand une instruction
  <code class="command">DO</code> est exécutée pour ce langage. Le paramètre qui lui
  est fourni est un pointeur vers une structure
  <code class="structname">InlineCodeBlock</code>, structure contenant des
  informations sur les paramètres de l'instruction <code class="command">DO</code>, en
  particulier le texte du bloc de code anonyme à exécuter. La fonction doit
  exécuter ce code.
 </p><p>
  Il est recommandé de placer toutes les déclarations de fonctions ainsi que
  la commande <code class="command">CREATE LANGUAGE</code> dans une
  <em class="firstterm">extension</em> pour qu'une simple commande
  <code class="command">CREATE EXTENSION</code> suffise à installer le langage. Voir
  <a class="xref" href="extend-extensions.html" title="38.17. Empaqueter des objets dans une extension">Section 38.17</a> pour plus d'informations sur
  l'écriture d'extensions.
 </p><p>
  Les langages procéduraux inclus dans la distribution standard sont de
  bons points de départ à l'écriture de son propre gestionnaire
  de langage. Les sources se trouvent dans le répertoire <code class="filename">src/pl</code>.
  La page de référence de <a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a> contient aussi
  certains détails utiles.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="nls-programmer.html" title="57.2. Pour le développeur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.2. Pour le développeur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/plhandler.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Chapitre 59. Écrire un wrapper de données distantes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/plhandler.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plhandler.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
