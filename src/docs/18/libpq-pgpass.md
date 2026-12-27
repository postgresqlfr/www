---
title: "32.16. Fichier de mots de passe"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Fichier de mots de passe</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/libpq-pgpass.html">17</a> / <a href="../16/libpq-pgpass.html">16</a> / <a href="../15/libpq-pgpass.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-envars.html" title="32.15. Variables d'environnement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-pgservice.html" title="32.17. Fichier des services de connexion">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.15. Variables d'environnement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.17. Fichier des services de connexion</td></tr></table></div></div>

## 32\.16\. Fichier de mots de passe { id="LIBPQ-PGPASS" }

<div class="pgContent"><a id="id-1.7.3.23.2" class="indexterm"></a><a id="id-1.7.3.23.3" class="indexterm"></a><p>
   Le fichier <code class="filename">.pgpass</code>, situé dans le répertoire personnel de
   l'utilisateur est un fichier contenant les mots de passe à utiliser si la
   connexion requiert un mot de passe (et si aucun mot de passe n'a été spécifié).
   Sur les systèmes Unix, le répertoire peut être indiqué par la variable
   d'environnement <code class="envar">HOME</code> ou, si indéfini, le répertoire personnel
   de l'utilisateur actuel. Sur Microsoft Windows, le fichier est nommé
   <code class="filename">%APPDATA%\postgresql\pgpass.conf</code> (où <code class="filename">%APPDATA%</code>
   fait référence au sous-répertoire Application Data du profil de l'utilisateur).
   De manière alternative, le fichier de mots de passe peut être spécifié en
   utilisant le paramètre de connexion <a class="xref" href="libpq-connect.html#LIBPQ-CONNECT-PASSFILE">passfile</a>
   ou la variable d'environnement <code class="envar">PGPASSFILE</code>.
  </p><p>
   Ce fichier devra être composé de lignes au format suivant (une ligne par connexion) :
   </p><pre class="synopsis"><em class="replaceable"><code>nom_hote</code></em>:<em class="replaceable"><code>port</code></em>:<em class="replaceable"><code>database</code></em>:<em class="replaceable"><code>nomutilisateur</code></em>:<em class="replaceable"><code>motdepasse</code></em> </pre><p>
   (Vous pouvez ajouter un rappel en commentaire dans le fichier en copiant
   cette ligne et en la précédant d'un dièse (<code class="literal">#</code>).)
   Chacun des quatre premiers champs peut être une valeur littérale ou
   <code class="literal">*</code>, qui correspond à tout.
   La première ligne correspondant aux paramètres de
   connexion sera utilisée (du coup, placez les entrées les plus spécifiques
   en premier lorsque vous utilisez des jokers). Si une entrée doit contenir
   <code class="literal">:</code> ou <code class="literal">\</code>, échappez ce caractère avec
   <code class="literal">\</code>. Le nom de l'hôte est rapproché du paramètre de connexion
   <code class="literal">host</code> s'il est spécifié, sinon au paramètre
   <code class="literal">hostaddr</code> si spécifié. Si ni l'un ni l'autre ne sont
   fournis, l'hôte <code class="literal">localhost</code> sera alors recherché.
   L'hôte <code class="literal">localhost</code> est également recherché si la connexion
   est une socket de domaine Unix et que le paramètre <code class="literal">host</code>
   correspond au répertoire par défaut de la <span class="application">libpq</span>.

   Sur un serveur secondaire, un champ <code class="literal">database</code> à
   <code class="literal">replication</code> correspond aux connexions de réplication
   par flux au serveur maître. À part cela, le champ <code class="literal">database</code>
   est d'une utilité limitée, puisque les utilisateurs ont le même mot de
   passe pour toutes les bases de données de l'instance.
  </p><p>
   Sur les systèmes Unix, les droits sur un fichier de mots de passe doivent
   interdire l'accès au groupe et au reste du monde ; faites-le avec une
   commande comme <code class="command">chmod 0600 ~/.pgpass</code>. Si les droits sont
   moins stricts, le fichier sera ignoré. Sur Microsoft Windows, il est
   supposé que le fichier est stocké dans un répertoire qui est sécurisé, donc
   aucune vérification des droits n'est effectuée.
  </p></div>
