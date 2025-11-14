type LogLevel = 'info' | 'warning' | 'error' | 'critical';

interface LogDetails {
  [key: string]: any;
}

class Logger {
  async log(level: LogLevel, message: string, details?: LogDetails, error?: Error) {
    const consoleMethod = level === 'critical' || level === 'error' ? 'error' : level === 'warning' ? 'warn' : 'info';
    console[consoleMethod](`[${level.toUpperCase()}]`, message, details || '');

    if (error) {
      console.error('Error details:', error);
    }
  }

  info(message: string, details?: LogDetails) {
    this.log('info', message, details);
  }

  warning(message: string, details?: LogDetails) {
    this.log('warning', message, details);
  }

  error(message: string, error?: Error, details?: LogDetails) {
    this.log('error', message, details, error);
  }

  critical(message: string, error?: Error, details?: LogDetails) {
    this.log('critical', message, details, error);
  }
}

export const logger = new Logger();

window.addEventListener('error', (event) => {
  logger.error('Uncaught error', event.error, {
    message: event.message,
    filename: event.filename,
    lineno: event.lineno,
    colno: event.colno,
  });
});

window.addEventListener('unhandledrejection', (event) => {
  logger.error('Unhandled promise rejection', event.reason, {
    reason: event.reason?.toString(),
  });
});
