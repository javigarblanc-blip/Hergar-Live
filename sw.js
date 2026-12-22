// HERGAR Live — trabajador viejo (de las primeras versiones del visor).
// v437: en algunos móviles seguía mandando este y OneSignal no conseguía apuntarlos a los avisos.
// Ahora se da de baja solo; el visor pone al abrirse el bueno (OneSignalSDKWorker.js) y vuelve a apuntar el móvil.
importScripts('OneSignalSDKWorker.js');
self.addEventListener('install', () => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(self.registration.unregister()); });
