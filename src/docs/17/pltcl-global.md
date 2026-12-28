---
title: "42.4. Données globales avec PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Données globales avec PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-global.html">18</a> / <strong>17</strong> / <a href="../16/pltcl-global.html">16</a> / <a href="../15/pltcl-global.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pltcl-data.html" title="42.3. Valeurs des données avec PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.3. Valeurs des données avec PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-global.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-dbaccess.html" title="42.5. Accès à la base de données depuis PL/Tcl">42.5. Accès à la base de données depuis PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 42\.4\. Données globales avec PL/Tcl { id="PLTCL-GLOBAL" }

<div class="pgContent"><a id="id-1.8.9.8.2" class="indexterm"></a><p>
   Quelque fois, il est utile d'avoir des données globales qui sont
   conservées entre deux appels à une fonction ou qui sont partagées entre
   plusieurs fonctions. Ceci peut être facilement obtenu car toutes les
   fonctions PL/Tcl exécutées dans une session partagent le même interpréteur
   Tcl sûr. Donc, toute variable globale Tcl est accessible aux appels de
   fonctions PL/Tcl et persisteront pour la durée de la session SQL (notez
   que les fonctions <span class="application">PL/TclU</span> partagent de la même façon les
   données globales mais elles sont dans un interpréteur Tcl différent et ne
   peuvent pas communiquer avec les fonctions PL/Tcl).
   C'est facile à faire en PL/Tcl mais il existe quelques restrictions qui
   doivent être comprises.
  </p><p>
   Pour des raisons de sécurité, PL/Tcl exécute les fonctions appelées par
   tout rôle SQL dans un interpréteur Tcl séparé pour ce rôle. Ceci empêche
   une interférence accidentelle ou malicieuse d'un utilisateur avec le
   comportement des fonctions PL/Tcl d'un autre utilisateur. Chaque
   interpréteur aura ses propres valeurs pour toutes les variables globales
   Tcl. Du coup, deux fonctions PL/Tcl partageront les mêmes variables
   globales si et seulement si elles sont exécutées par le même rôle SQL.
   Dans une application où une seule session exécute du code sous plusieurs
   rôles SQL(via des fonctions <code class="literal">SECURITY DEFINER</code>, l'utilisation
   de <code class="command">SET ROLE</code>, etc), vous pouvez avoir besoin de mettre des
   étapes explicites pour vous assurer que les fonctions PL/Tcl peuvent
   partager des données. Pour cela, assurez-vous que les fonctions qui doivent
   communiques ont pour propriétaire le même utilisateur et marquez-les avec
   l'option <code class="literal">SECURITY DEFINER</code>. Bien sûr, vous devez faire attention
   à ce que de telles fonctions ne puissent pas être utilisées pour faire
   des choses non souhaitées.
  </p><p>
   Toutes les fonctions PL/TclU utilisées dans une session s'exécutent avec
   le même interpréteur Tcl, qui est bien sûr différent des interpréteurs
   utilisées pour les fonctions PL/Tcl. Donc les données globales sont
   automatiquement partagées entre des fonctions PL/TclU. Ceci n'est pas
   considéré comme un risque de sécurité parce que toutes les fonctions
   PL/TclU s'exécutent dans le même niveau de confiance, celui d'un
   superutilisateur.
  </p><p>
   Pour aider à la protection des fonctions PL/Tcl sur les interférences non
   intentionnelles, un tableau global est rendu disponible pour chaque
   fonction via la commande <code class="function">upvar</code>. Le nom global de cette
   variable est le nom interne de la fonction alors que le nom local est
   <code class="literal">GD</code>. Il est recommandé d'utiliser <code class="literal">GD</code> pour les
   données privées persistantes d'une fonction. Utilisez les variables globales
   Tcl uniquement pour les valeurs que vous avez l'intention de partager avec
   les autres fonctions. (Notez que les tableaux
   <code class="literal">GD</code> sont seulement globaux à l'intérieur d'un interpréteur
   particulier, pour qu'ils ne franchissent pas les restrictions de sécurité
   mentionnées ci-dessus.)
  </p><p>
   Un exemple de l'utilisation de <code class="literal">GD</code> apparaît dans l'exemple
   <code class="function">spi_execp</code> ci-dessous.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pltcl-data.html" title="42.3. Valeurs des données avec PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.3. Valeurs des données avec PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-global.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-dbaccess.html" title="42.5. Accès à la base de données depuis PL/Tcl">42.5. Accès à la base de données depuis PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pltcl-global.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pltcl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
