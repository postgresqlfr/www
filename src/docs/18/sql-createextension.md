---
title: "CREATE EXTENSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE EXTENSION</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createextension.html">17</a> / <a href="../16/sql-createextension.html">16</a> / <a href="../15/sql-createextension.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE EVENT TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createextension.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER">CREATE FOREIGN DATA WRAPPER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEEXTENSION"></a><div class="titlepage"></div><a id="id-1.9.3.64.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE EXTENSION</span>

<div class="pgContent"><p>CREATE EXTENSION — installe une nouvelle extension</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE EXTENSION [ IF NOT EXISTS ] <em class="replaceable"><code>nom_extension</code></em>
    [ WITH ] [ SCHEMA <em class="replaceable"><code>nom_schema</code></em> ]
             [ VERSION <em class="replaceable"><code>version</code></em> ]
             [ CASCADE ]
  </pre></div>

## Description { id="id-1.9.3.64.5" }

<div class="pgContent"><p>
   <code class="command">CREATE EXTENSION</code> charge une nouvelle extension dans la
   base de donnée courante. Il ne doit pas y avoir d'extension déjà chargée
   portant le même nom.
  </p><p>
   L'utilisateur qui exécute <code class="command">CREATE EXTENSION</code> devient le
   propriétaire de l'extension, ce qui est important pour les vérifications de
   droit ultérieurement, et devient aussi normalement le propriétaire de tout
   objet créé par le script de l'extension.
  </p><p>
   Charger une extension nécessite normalement les même droits que pour créer
   les objets qui le composent. Pour beaucoup d'extensions, cela signifie que
   l'attribut <code class="literal">SUPERUSER</code> est nécessaire. Néanmoins, si
   l'extension est marquée <em class="firstterm">de confiance</em> dans son
   fichier confiance, alors elle peut être installée par tout utilisateur
   disposant du droit <code class="literal">CREATE</code> sur la base de données
   actuelle. Dans ce cas, l'objet extension sera la propriété de l'utilisateur
   appelant, mais les objets contenus auront pour propriétaire le
   superutilisateur (sauf si le script de l'extension ne les affecte lui même
   à l'utilisateur appelant). Cette configuration donne à l'utilisateur
   appelant le droit de supprimer l'extension, mais pas de modifier les objets
   individuels qu'elle contient.
  </p><p>
   Le chargement d'une extension nécessite les mêmes droits que ceux
   qui permettent la création de ses objets. La plupart des extensions
   nécessitent ainsi des droits superutilisateur ou d'être le propriétaire
   de la base de donnée.
   L'utilisateur qui lance la commande <code class="command">CREATE EXTENSION</code>
   devient alors le propriétaire de l'extension (une vérification ultérieure
   des droits permettra de le confirmer) et le propriétaire de chacun
   des objets créé par le script de l'extension.
  </p></div>

## Paramètres { id="id-1.9.3.64.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si une extension de même nom existe déjà.
      Un simple message d'avertissement est alors rapporté. À noter que l'extension
      existante n'a potentiellement aucun lien avec l'extension qui aurait pu être créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Le nom de l'extension à installer. <span class="productname">PostgreSQL</span>
      créera alors l'extension en utilisant les instructions du fichier de
      contrôle <code class="filename"><em class="replaceable"><code>extension_name</code></em>.control</code>,
      trouvé via le chemin de contrôle de l'extension du serveur (configuré par
      <a class="xref" href="runtime-config-client.html#GUC-EXTENSION-CONTROL-PATH">extension_control_path</a>.)
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schema</code></em></span></dt><dd><p>
      Le nom du schéma dans lequel installer les objets de l'extension, en supposant
      que l'extension permette de déplacer ses objets dans un autre schéma.
      Le schéma en question doit exister au préalable.
      Si ce nom n'est pas spécifié et que le fichier de contrôle de l'extension
      ne spécifie pas de schéma, le schéma par défaut en cours sera utilisé.
     </p><p>
      Si l'extension indique un paramètre <code class="literal">schema</code> dans son
      fichier contrôle, alors ce schéma ne peut pas être surchargé avec une
      clause <code class="literal">SCHEMA</code>. Habituellement, une erreur est levée
      si une clause <code class="literal">SCHEMA</code> est indiquée et qu'elle entre en
      conflit avec le paramètre <code class="literal">schema</code> de l'extension.
      Néanmoins, si la clause <code class="literal">CASCADE</code> est aussi indiquée,
      alors <em class="replaceable"><code>nom_schema</code></em> est ignoré
      s'il y a conflit. Le <em class="replaceable"><code>nom_schema</code></em> indiqué sera utilisé pour
      l'installation de toute extension qui ne précise pas
      <code class="literal">schema</code> dans son fichier contrôle.
     </p><p>
      Rappelez-vous que l'extension en soit n'est pas considérée comme étant
      dans un schéma. Les extensions ont des noms non qualifiés qui doivent
      être uniques au niveau de la base de données. Par contre, les objets
      appartenant à l'extension peuvent être dans des schémas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>version</code></em></span></dt><dd><p>
      La version de l'extension à installer. Il peut s'agir d'un identifiant
      autant que d'une chaîne de caractère. La version par défaut est celle
      spécifiée dans le fichier de contrôle de l'extension.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Installe automatiquement toute extension non déjà présente dont cette extension dépend.
      Leurs dépendances sont aussi automatiquement installées, récursivement. La clause
      <code class="literal">SCHEMA</code>, si elle est indiquée, s'applique à toutes les extensions
      installées de cette façon. Les autres options de l'instruction ne sont pas appliquées
      aux extensions créées automatiquement. En particulier, leurs versions par défaut
      sont toujours sélectionnées.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.64.7" }

<div class="pgContent"><p>
   Avant d'utiliser la commande <code class="command">CREATE EXTENSION</code> pour charger
   une extension dans une base de données, il est nécessaire d'installer les fichiers qui l'accompagnent.
   Les informations de <a class="link" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Modules supplémentaires fournis</a>
   permettent d'installer les extensions fournies avec <span class="productname">PostgreSQL</span>.
  </p><p>
   Les extensions disponibles à l'installation sur le serveur peuvent être identifiées au moyen des vues systèmes
   <a class="link" href="view-pg-available-extensions.html" title="53.3. pg_available_extensions"><code class="structname">pg_available_extensions</code></a>
   et
   <a class="link" href="view-pg-available-extension-versions.html" title="53.4. pg_available_extension_versions"><code class="structname">pg_available_extension_versions</code></a>.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Installer une extension en tant que superutilisateur nécessite d'avoir
    confiance dans le fait que l'auteur de l'extension a écrit le script
    d'installation avec la sécurité en tpete. Il n'est pas particulièrement
    compliqué pour un utilisateur ayant de mauvaises intentions de créer des
    objets de type cheval de Troie qui comprométeront une exécution ultérieure
    d'un script d'extension mal écrit, permettant à l'utilisateur d'acquérir
    des droits superutilisateur. Néanmoins, les objets chevaux de Troie sont
    seulement dangereux s'ils se trouvent dans le
    <code class="varname">search_path</code> lors de l'exécution du script, signifiant
    qu'ils sont dans le schéma d'installation de l'extension ou dans le schéma
    d'une extension dont l'extension installée dépend. De ce fait, une bonne
    règle lors de la gestion d'extensions dont les scripts n'ont pas été
    validés est de les installer seulement dans des schémas pour lesquels le
    droit CREATE n'a pas été et ne sera jamais donné à des utilisateurs qui ne
    bénéficient pas d'une confiance complète. De même pour toute extension
    dont elle dépend.
   </p><p>
    Les extensions fournies avec <span class="productname">PostgreSQL</span> sont
    supposées être sécurisées contre les attaques à l'installation de ce type,
    sauf quelques unes dépendant d'autres extensions. Comme indiqué dans la
    documentation pour ces extensions, elles devraient être installées dans
    des schémas sécurisés ou installés dans les mêmes schémas que celles des
    extensions dont elles dépendant, ou les deux.
   </p></div><p>
   Pour obtenir des informations sur l'écriture de nouvelles extensions, consultez
   <a class="xref" href="extend-extensions.html" title="36.17. Empaqueter des objets dans une extension">Section 36.17</a>.
  </p></div>

## Exemples { id="id-1.9.3.64.8" }

<div class="pgContent"><p>
   Installer l'extension <a class="link" href="hstore.html" title="F.17. hstore -- type de données clé/valeur hstore">hstore</a> dans la base de
   données courante, en plaçant ses objets dans le schéma
   <code class="literal">addons</code> :
   </p></div>

```sql
CREATE EXTENSION hstore SCHEMA addons;
   
```

<div class="pgContent"><p>
   Une autre façon d'accomplir la même chose :
   </p></div>

```sql
SET search_path = addons;
CREATE EXTENSION hstore;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.64.9" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE EXTENSION</code> est spécifique à
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.64.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="refentrytitle">ALTER EXTENSION</span></a>, <a class="xref" href="sql-dropextension.html" title="DROP EXTENSION"><span class="refentrytitle">DROP EXTENSION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE EVENT TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createextension.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER">CREATE FOREIGN DATA WRAPPER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createextension.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_extension.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
