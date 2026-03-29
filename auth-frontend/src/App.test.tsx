/**
 * @vitest-environment jsdom
 */
import { describe, it, expect } from 'vitest'; // Add 'expect' here
import { render, screen } from '@testing-library/react';
import App from './App';
import '@testing-library/jest-dom';

describe('App Component', () => {
  it('renders the login heading', () => {
    render(<App />);
    // Testing logic here
  });
});
